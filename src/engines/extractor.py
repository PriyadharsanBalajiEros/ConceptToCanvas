from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from src.core.config import PipelineConfig


class ExtractionEngine:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.config.ensure_dirs()
        self.converter = None
        print("Using pdftext + rendered page images for extraction.")

    def _init_llm(self) -> None:
        print("Gemma extraction is skipped; using structured textbook extraction for better stability.")

    def extract_pdf_content(self, pdf_path: Path) -> tuple[str, list[str], list[dict[str, Any]]]:
        from pdftext.extraction import paginated_plain_text_output

        page_texts = paginated_plain_text_output(str(pdf_path))
        markdown_text = "\n\n".join(page_texts)
        figure_assets = self._render_relevant_pages(pdf_path, page_texts)
        return markdown_text, page_texts, figure_assets

    def _extract_json_string(self, text: str) -> str | None:
        fenced = re.search(r"```(?:json)?\s*(\{.*\}|\[.*\])\s*```", text, re.DOTALL)
        if fenced:
            return fenced.group(1)

        for start_char, end_char in (("{", "}"), ("[", "]")):
            start = text.find(start_char)
            end = text.rfind(end_char)
            if start != -1 and end != -1 and end > start:
                return text[start : end + 1]
        return None

    def _clean_title(self, text: str) -> str:
        return " ".join(
            text.replace("**", "").replace("__", "").replace("*", "").replace("_", "").split()
        )

    def _clean_line(self, text: str) -> str:
        return " ".join(text.replace("\u00a0", " ").split())

    def _should_skip_line(self, text: str) -> bool:
        if not text:
            return False
        lowered = text.lower()
        if lowered == "www.tntextbooks.in":
            return True
        if "12th physics_vol" in lowered and "indd" in lowered:
            return True
        if re.fullmatch(r"\d+\s+unit\s+\d+\s+electrostatics", lowered):
            return True
        if re.fullmatch(r"unit\s+\d+\s+electrostatics\s+\d+", lowered):
            return True
        return False

    def _is_numbered_heading(self, text: str) -> bool:
        return bool(re.fullmatch(r"\d+(?:\.\d+)+", text))

    def _looks_like_heading_fragment(self, text: str) -> bool:
        if not text or len(text) > 120:
            return False
        if text.startswith(("(", "•", "-", "Figure", "EXAMPLE")):
            return False
        if re.search(r"[=]", text):
            return False
        letters = sum(char.isalpha() for char in text)
        if letters < 4:
            return False
        punctuation = sum(char in ".?!" for char in text)
        return punctuation == 0 or text.isupper()

    def _looks_like_heading_continuation(self, text: str) -> bool:
        cleaned = self._clean_line(text)
        if not self._looks_like_heading_fragment(cleaned):
            return False
        if "," in cleaned or ":" in cleaned:
            return False
        if len(cleaned) > 40:
            return False
        return len(cleaned.split()) <= 5

    def _normalize_structured_lines(self, markdown_text: str) -> list[str]:
        raw_lines = markdown_text.splitlines()
        lines: list[str] = []
        index = 0
        while index < len(raw_lines):
            line = self._clean_line(raw_lines[index])
            if self._should_skip_line(line):
                index += 1
                continue
            if not line:
                if lines and lines[-1] != "":
                    lines.append("")
                index += 1
                continue

            if self._is_numbered_heading(line):
                fragments: list[str] = []
                probe = index + 1
                while probe < len(raw_lines) and len(fragments) < 3:
                    candidate = self._clean_line(raw_lines[probe])
                    if not candidate:
                        if fragments:
                            break
                        probe += 1
                        continue
                    if self._should_skip_line(candidate):
                        probe += 1
                        continue
                    if self._looks_like_heading_fragment(candidate):
                        fragments.append(candidate)
                        probe += 1
                        continue
                    break
                if fragments:
                    lines.append(f"{line} {' '.join(fragments)}")
                    index = probe
                    continue

            inline_match = re.match(r"^(\d+(?:\.\d+)+)\s+(.+)$", line)
            if inline_match:
                heading = line
                probe = index + 1
                fragments: list[str] = []
                while probe < len(raw_lines) and len(fragments) < 2:
                    candidate = self._clean_line(raw_lines[probe])
                    if not candidate:
                        probe += 1
                        continue
                    if self._should_skip_line(candidate):
                        probe += 1
                        continue
                    if self._looks_like_heading_continuation(candidate):
                        fragments.append(candidate)
                        probe += 1
                        continue
                    break
                if fragments:
                    heading = f"{heading} {' '.join(fragments)}"
                    index = probe
                else:
                    index += 1
                lines.append(heading)
                continue

            lines.append(line)
            index += 1

        while lines and not lines[-1]:
            lines.pop()
        return lines

    def _build_numbered_sections(self, markdown_text: str) -> list[dict[str, Any]]:
        lines = self._normalize_structured_lines(markdown_text)
        heading_pattern = re.compile(r"^(?P<number>\d+(?:\.\d+)+)\s+(?P<title>.+)$")
        sections: list[dict[str, Any]] = []
        current: dict[str, Any] | None = None
        buffer: list[str] = []

        def flush_current() -> None:
            nonlocal current, buffer
            if current is None:
                buffer = []
                return
            body_lines = [line for line in buffer if line]
            body_text = "\n".join(body_lines).strip()
            if len(body_text) >= 80:
                current["body"] = body_text
                sections.append(current)
            current = None
            buffer = []

        for line in lines:
            heading_match = heading_pattern.match(line)
            if heading_match:
                title = self._clean_title(heading_match.group("title"))
                if self._looks_like_heading_fragment(title):
                    flush_current()
                    current = {
                        "number": heading_match.group("number"),
                        "title": title,
                    }
                    continue
            if current is not None:
                buffer.append(line)
        flush_current()
        return sections

    def _split_into_chunks(self, text: str, max_sentences: int = 5) -> list[str]:
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
        if not sentences:
            return []
        chunks = []
        for index in range(0, len(sentences), max_sentences):
            chunks.append(" ".join(sentences[index : index + max_sentences]))
        return chunks

    def _extract_figure_mentions(self, markdown_text: str) -> list[dict[str, str]]:
        figures: list[dict[str, str]] = []
        patterns = [
            r"!\[(?P<alt>[^\]]*)\]\((?P<path>[^)]+)\)",
            r"(?P<label>Figure\s+\d+[A-Za-z0-9.\-]*)[:\s-]+(?P<caption>[^\n]+)",
            r"(?P<label>Fig\.\s*\d+[A-Za-z0-9.\-]*)[:\s-]+(?P<caption>[^\n]+)",
        ]
        for pattern in patterns:
            for match in re.finditer(pattern, markdown_text, re.IGNORECASE):
                group_dict = match.groupdict()
                figures.append(
                    {
                        "label": (group_dict.get("label") or group_dict.get("alt") or "Figure").strip(),
                        "caption": (group_dict.get("caption") or group_dict.get("alt") or "").strip(),
                        "path": (group_dict.get("path") or "").strip(),
                    }
                )
        unique = []
        seen = set()
        for figure in figures:
            key = (figure["label"], figure["caption"], figure["path"])
            if key in seen:
                continue
            seen.add(key)
            unique.append(figure)
        return unique[:20]

    def _page_needs_snapshot(self, text: str) -> bool:
        lowered = text.lower()
        keywords = [
            "figure",
            "fig.",
            "table",
            "diagram",
            "picture",
            "image",
            "map",
            "graph",
            "chart",
        ]
        return any(keyword in lowered for keyword in keywords)

    def _render_relevant_pages(self, pdf_path: Path, page_texts: list[str]) -> list[dict[str, Any]]:
        import pypdfium2 as pdfium

        output_dir = self.config.images_dir / pdf_path.stem
        output_dir.mkdir(parents=True, exist_ok=True)

        pdf = pdfium.PdfDocument(str(pdf_path))
        assets: list[dict[str, Any]] = []
        try:
            for page_index, page_text in enumerate(page_texts):
                if not self._page_needs_snapshot(page_text):
                    continue
                page = pdf[page_index]
                bitmap = page.render(scale=2)
                image = bitmap.to_pil()
                image_path = output_dir / f"page_{page_index + 1:03d}.png"
                image.save(image_path)
                assets.append(
                    {
                        "page": page_index + 1,
                        "path": str(image_path),
                        "caption": "Snapshot of a textbook page containing a figure, table, or visual explanation.",
                    }
                )
        finally:
            pdf.close()
        return assets[:20]

    def _build_book_context(self, markdown_text: str, figure_assets: list[dict[str, Any]]) -> dict[str, Any]:
        figures = self._extract_figure_mentions(markdown_text)
        equations = re.findall(r"\$([^$]+)\$", markdown_text)[:20]
        paragraphs = [p.strip() for p in markdown_text.split("\n\n") if len(p.strip()) > 80]
        return {
            "figures": figures,
            "page_images": figure_assets,
            "equations": equations,
            "text_preview": paragraphs[:12],
        }

    def _heuristic_subtopics(self, markdown_text: str, pdf_name: str) -> list[dict[str, Any]]:
        sections: list[dict[str, Any]] = []
        headings = list(re.finditer(r"^\s{0,3}(#{1,6}\s+.+)$", markdown_text, re.MULTILINE))
        figures = self._extract_figure_mentions(markdown_text)

        if headings:
            for index, match in enumerate(headings):
                heading = self._clean_title(match.group(1).lstrip("#").strip())
                start = match.end()
                end = headings[index + 1].start() if index + 1 < len(headings) else len(markdown_text)
                body = markdown_text[start:end].strip()
                if len(body) < 30:
                    continue
                chunks = self._split_into_chunks(body, max_sentences=4)
                figure_context = [f for f in figures if heading.lower()[:20] in f"{f['label']} {f['caption']}".lower()]
                sections.append(
                    {
                        "title": heading,
                        "content": chunks[:2],
                        "full_coverage_points": chunks[:5],
                        "equations": re.findall(r"\$([^$]+)\$", body)[:5],
                        "figure_notes": figure_context[:3],
                        "misconception": "Students may understand the words but miss the underlying pattern or relation.",
                        "animation_goal": "Use motion, transformation, and a concrete example to explain the idea.",
                    }
                )

        if not sections:
            numbered_sections = self._build_numbered_sections(markdown_text)
            for item in numbered_sections:
                body = item["body"]
                chunks = self._split_into_chunks(body, max_sentences=2)
                if not chunks:
                    continue
                heading = f"{item['number']} {item['title']}"
                figure_context = [
                    figure
                    for figure in figures
                    if item["number"] in f"{figure['label']} {figure['caption']}"
                    or item["title"].lower()[:20] in f"{figure['label']} {figure['caption']}".lower()
                ]
                sections.append(
                    {
                        "title": heading,
                        "content": chunks[:3],
                        "full_coverage_points": chunks[:8],
                        "equations": re.findall(r"\$([^$]+)\$", body)[:6],
                        "figure_notes": figure_context[:3],
                        "misconception": "Students may follow the wording but miss the physical meaning or application.",
                        "animation_goal": "Break the idea into a visual sequence with one concrete example and one takeaway.",
                    }
                )

        if not sections:
            paragraphs = [p.strip() for p in markdown_text.split("\n\n") if len(p.strip()) > 100]
            for index, paragraph in enumerate(paragraphs[:8], start=1):
                chunks = self._split_into_chunks(paragraph, max_sentences=3)
                sections.append(
                    {
                        "title": f"Key Section {index}",
                        "content": chunks[:2],
                        "full_coverage_points": chunks[:4],
                        "equations": re.findall(r"\$([^$]+)\$", paragraph)[:4],
                        "figure_notes": figures[:2] if index == 1 else [],
                        "misconception": "Students may memorize the statement without seeing why it works.",
                        "animation_goal": "Illustrate the idea step by step with one intuitive visual example.",
                    }
                )

        return sections or [
            {
                "title": "Introduction",
                "content": self._split_into_chunks(markdown_text[:3000], max_sentences=3),
                "full_coverage_points": self._split_into_chunks(markdown_text[:5000], max_sentences=3),
                "equations": [],
                "figure_notes": figures[:2],
                "misconception": "This chapter needs a gentle setup before formal details.",
                "animation_goal": "Start with a motivating visual and then move into the text explanation.",
            }
        ]

    def extract_subtopics(self, markdown_text: str, pdf_name: str, figure_assets: list[dict[str, Any]]) -> dict[str, Any]:
        book_context = self._build_book_context(markdown_text, figure_assets)
        return {
            "source_pdf": pdf_name,
            "book_context": book_context,
            "subtopics": self._heuristic_subtopics(markdown_text, pdf_name),
        }

    def process_directory(self) -> None:
        input_path = self.config.input_dir
        if input_path.is_file():
            pdf_files = [input_path] if input_path.suffix.lower() == ".pdf" else []
            source_label = str(input_path)
        else:
            pdf_files = sorted(input_path.glob("*.pdf"))
            source_label = str(input_path)
        if self.config.max_pdfs is not None:
            pdf_files = pdf_files[: self.config.max_pdfs]

        print(f"Found {len(pdf_files)} PDF(s) in {source_label}")
        for pdf_file in pdf_files:
            markdown_path = self.config.markdown_dir / f"{pdf_file.stem}.md"
            json_path = self.config.json_dir / f"{pdf_file.stem}.json"

            print(f"Processing {pdf_file.name} ...")
            markdown_content, page_texts, figure_assets = self.extract_pdf_content(pdf_file)
            markdown_path.write_text(markdown_content, encoding="utf-8")

            structured = self.extract_subtopics(markdown_content, pdf_file.name, figure_assets)
            structured["page_count"] = len(page_texts)
            json_path.write_text(json.dumps(structured, indent=2), encoding="utf-8")
            print(f"Saved {markdown_path.name} and {json_path.name}")
