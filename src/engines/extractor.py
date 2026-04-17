from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

import torch

from src.core.config import PipelineConfig


class ExtractionEngine:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.config.ensure_dirs()
        self.converter = self._init_marker()
        self.tokenizer = None
        self.model = None
        self._init_llm()

    def _init_marker(self):
        if not self.config.use_marker:
            print("Marker disabled by config.")
            return None
        try:
            print("Loading Marker PDF models (this may take a minute)...")
            from marker.converters.pdf import PdfConverter
            from marker.models import create_model_dict

            artifact_dict = create_model_dict()
            print("Marker models loaded.")
            return PdfConverter(artifact_dict=artifact_dict)
        except Exception as exc:
            print(f"Marker unavailable: {exc}")
            return None

    def _init_llm(self) -> None:
        if not self.config.use_llm:
            print("Extraction LLM disabled, using heuristic topic extraction.")
            return
        try:
            from transformers import AutoModelForCausalLM, AutoTokenizer

            if not self.config.model_dir.exists():
                print(f"Model directory {self.config.model_dir} does not exist. Skipping LLM.")
                return

            print(f"Loading extraction model from {self.config.model_dir} ...")
            self.tokenizer = AutoTokenizer.from_pretrained(str(self.config.model_dir), trust_remote_code=True)
            self.model = AutoModelForCausalLM.from_pretrained(
                str(self.config.model_dir),
                torch_dtype=torch.bfloat16,
                device_map="auto",
                trust_remote_code=True,
            )
            self.model.eval()
            print("Extraction LLM ready.")
        except Exception as exc:
            print(f"LLM unavailable, using heuristic topic extraction: {exc}")
            self.tokenizer = None
            self.model = None

    def pdf_to_markdown(self, pdf_path: Path) -> str:
        if self.converter is not None:
            rendered = self.converter(str(pdf_path))
            return rendered.markdown

        command = ["pdftotext", str(pdf_path), "-"]
        try:
            completed = subprocess.run(command, check=True, capture_output=True, text=True)
            return completed.stdout
        except FileNotFoundError:
            try:
                from pdftext.extraction import plain_text_output
                return plain_text_output(str(pdf_path))
            except ImportError:
                return "PDF extraction failed: no tools available."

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

    def _generate_text(self, system_prompt: str, user_prompt: str, max_new_tokens: int = 2048) -> str:
        if self.model is None or self.tokenizer is None:
            raise RuntimeError("LLM not initialized")

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        prompt = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
        )
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=False,
                pad_token_id=self.tokenizer.eos_token_id,
            )
        new_tokens = outputs[0][inputs["input_ids"].shape[-1] :]
        return self.tokenizer.decode(new_tokens, skip_special_tokens=True).strip()

    def _heuristic_subtopics(self, markdown_text: str, pdf_name: str) -> list[dict[str, Any]]:
        sections: list[dict[str, Any]] = []
        pattern = re.compile(r"^\s{0,3}(#{1,6}\s+.+)$", re.MULTILINE)
        headings = list(pattern.finditer(markdown_text))

        if headings:
            for index, match in enumerate(headings):
                heading = match.group(1).lstrip("#").strip()
                heading = heading.replace("**", "").replace("__", "").replace("*", "").replace("_", "")
                
                start = match.end()
                end = headings[index + 1].start() if index + 1 < len(headings) else len(markdown_text)
                body = markdown_text[start:end].strip()
                
                # Split into paragraphs and take the most meaningful one
                paragraphs = [p.strip() for p in body.split("\n\n") if len(p.strip()) > 50]
                if paragraphs:
                    # Take first paragraph, limit to 4 sentences
                    sentences = re.split(r'(?<=[.!?])\s+', paragraphs[0])
                    summary = " ".join(sentences[:4])
                else:
                    summary = "Detailed exploration of " + heading

                if len(body) < 15:
                    continue
                sections.append(
                    {
                        "title": heading,
                        "content": summary,
                        "equations": re.findall(r"\$([^$]+)\$", body)[:3],
                        "misconception": "Ensure you follow each logical step carefully.",
                    }
                )

        if not sections:
            # Fallback if no headings found
            paragraphs = [p.strip() for p in markdown_text.split("\n\n") if len(p.strip()) > 100]
            for index, paragraph in enumerate(paragraphs[:8], start=1):
                sentences = re.split(r'(?<=[.!?])\s+', paragraph)
                summary = " ".join(sentences[:3])
                sections.append(
                    {
                        "title": f"Key Section {index}",
                        "content": summary,
                        "equations": re.findall(r"\$([^$]+)\$", paragraph)[:3],
                        "misconception": "Check the assumptions made in this proof or explanation.",
                    }
                )

        return sections or [
            {
                "title": "Introduction",
                "content": markdown_text[:3000],
                "equations": [],
                "misconception": "General overview topic.",
            }
        ]

    def extract_subtopics(self, markdown_text: str, pdf_name: str) -> dict[str, Any]:
        if self.model is None or self.tokenizer is None:
            return {
                "source_pdf": pdf_name,
                "subtopics": self._heuristic_subtopics(markdown_text, pdf_name),
            }

        prompt = f"""
Analyze the following NCERT chapter content and extract a structured list of teachable subtopics.

Return valid JSON only with this schema:
{{
  "source_pdf": "{pdf_name}",
  "subtopics": [
    {{
      "title": "subtopic title",
      "content": "2-5 sentence explanation",
      "equations": ["latex or plain math"],
      "misconception": "one common student misunderstanding"
    }}
  ]
}}

Keep the number of subtopics between 3 and 10.
Chapter content:
{markdown_text[:15000]}
"""
        try:
            raw_output = self._generate_text(
                "You are an expert curriculum designer. Output only valid JSON.",
                prompt,
                max_new_tokens=4000,
            )
            extracted = self._extract_json_string(raw_output)
            if extracted:
                data = json.loads(extracted)
                if isinstance(data.get("subtopics"), list) and data["subtopics"]:
                    data["source_pdf"] = pdf_name
                    return data
        except Exception as exc:
            print(f"LLM extraction failed: {exc}")

        print("Falling back to heuristic extraction.")
        return {
            "source_pdf": pdf_name,
            "subtopics": self._heuristic_subtopics(markdown_text, pdf_name),
        }

    def process_directory(self) -> None:
        pdf_files = sorted(self.config.input_dir.glob("*.pdf"))
        if self.config.max_pdfs is not None:
            pdf_files = pdf_files[: self.config.max_pdfs]

        print(f"Found {len(pdf_files)} PDF(s) in {self.config.input_dir}")
        for pdf_file in pdf_files:
            markdown_path = self.config.markdown_dir / f"{pdf_file.stem}.md"
            json_path = self.config.json_dir / f"{pdf_file.stem}.json"
            
            # Skip if already processed to save time/compute if restarting
            if markdown_path.exists() and json_path.exists():
                print(f"Skipping {pdf_file.name} (already processed)")
                continue

            print(f"Processing {pdf_file.name} ...")
            markdown_content = self.pdf_to_markdown(pdf_file)
            markdown_path.write_text(markdown_content, encoding="utf-8")

            structured = self.extract_subtopics(markdown_content, pdf_file.name)
            json_path.write_text(json.dumps(structured, indent=2), encoding="utf-8")
            print(f"Saved {markdown_path.name} and {json_path.name}")
