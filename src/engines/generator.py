from __future__ import annotations

import json
import re
import unicodedata
from typing import Any

import torch

from src.core.config import PipelineConfig
from src.core.gemma_loader import check_gemma_support, load_text_generation_gemma


class ManimGenerator:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.config.ensure_dirs()
        self.tokenizer = None
        self.model = None
        self._init_llm()

    def _init_llm(self) -> None:
        if not self.config.use_llm:
            print("Gemma script generation disabled, using template Manim scripts.")
            return
        support = check_gemma_support(self.config.model_dir)
        if not support.ok:
            message = f"Gemma script generation unavailable: {support.reason}"
            if self.config.allow_llm_fallback:
                print(message)
                self.tokenizer = None
                self.model = None
                return
            raise RuntimeError(message)

        try:
            print(f"Loading Gemma script generation model from {self.config.model_dir} ...")
            self.tokenizer, self.model = load_text_generation_gemma(self.config.model_dir)
            print("Gemma script generation model ready.")
        except Exception as exc:
            message = f"Gemma script generation unavailable: {exc}"
            if self.config.allow_llm_fallback:
                print(message)
                self.tokenizer = None
                self.model = None
                return
            raise RuntimeError(message)

    def _generate_text(self, system_prompt: str, user_prompt: str, max_new_tokens: int = 4096) -> str:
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

    def _extract_python(self, text: str) -> str:
        fenced = re.search(r"```python\s*(.*?)```", text, re.DOTALL)
        if fenced:
            return fenced.group(1).strip()
        return text.strip()

    def _script_has_banned_patterns(self, script: str) -> list[str]:
        banned_patterns = [
            r"\bRunInAnimation\(",
            r"\bShowCreation\(",
            r"\.get_boundary_path\(",
            r"\.boundary_path\b",
            r"\balways_redraw\(",
            r"\bTracedPath\(",
            r"\bUpdateFromFunc\(",
            r"SurroundingRectangle\([^\n]*\.n2p\(",
            r"\bMathTex\(",
            r"\bTex\(",
        ]
        hits = []
        for pattern in banned_patterns:
            if re.search(pattern, script):
                hits.append(pattern)
        return hits

    def _validate_generated_script(self, script: str) -> tuple[bool, str]:
        if "class MainScene" not in script:
            return False, "missing MainScene"
        banned_hits = self._script_has_banned_patterns(script)
        if banned_hits:
            return False, "banned patterns: " + ", ".join(banned_hits)
        try:
            compile(script, "<generated_manim_script>", "exec")
        except Exception as exc:
            return False, f"python compile failed: {exc}"
        return True, "ok"

    def _sanitize_text(self, text: str) -> str:
        if not isinstance(text, str):
            text = str(text)
        # Remove markdown bold/italic markers
        text = text.replace("**", "").replace("__", "").replace("*", "").replace("_", "")
        normalized = unicodedata.normalize("NFKD", text)
        normalized = normalized.encode("ascii", "ignore").decode("ascii")
        return " ".join(normalized.split())

    def _normalize_chunks(self, value: Any, max_items: int = 4) -> list[str]:
        if isinstance(value, list):
            items = [self._sanitize_text(item) for item in value if self._sanitize_text(item)]
            return items[:max_items]
        text = self._sanitize_text(value)
        if not text:
            return []
        parts = [part.strip() for part in re.split(r'(?<=[.!?])\s+', text) if part.strip()]
        return parts[:max_items]

    def _should_chunk_book(self, data: dict[str, Any]) -> bool:
        subtopics = data.get("subtopics", [])
        page_count = int(data.get("page_count") or 0)
        return len(subtopics) > 10 or page_count > 20

    def _chunk_subtopics(self, subtopics: list[dict[str, Any]], chunk_size: int = 6) -> list[list[dict[str, Any]]]:
        return [subtopics[index : index + chunk_size] for index in range(0, len(subtopics), chunk_size)]

    def _extract_json_payload(self, text: str) -> Any:
        json_blob = re.search(r"```json\s*(.*?)```", text, re.DOTALL)
        payload = json_blob.group(1).strip() if json_blob else text.strip()
        start = payload.find("[")
        end = payload.rfind("]")
        if start != -1 and end != -1 and end > start:
            payload = payload[start : end + 1]
        return json.loads(payload)

    def _generate_storyboard_chunk(
        self,
        chunk_subtopics: list[dict[str, Any]],
        book_context: dict[str, Any],
        chunk_index: int,
        total_chunks: int,
    ) -> list[dict[str, Any]]:
        if self.model is None or self.tokenizer is None:
            return chunk_subtopics

        chunk_payload = json.dumps(chunk_subtopics, indent=2)
        context_payload = json.dumps(
            {
                "figures": book_context.get("figures", [])[:8],
                "equations": book_context.get("equations", [])[:8],
                "text_preview": book_context.get("text_preview", [])[:4],
            },
            indent=2,
        )
        prompt = f"""
Convert this textbook chunk into a structured animation storyboard for Manim.
This is chunk {chunk_index} of {total_chunks} from one longer book.

Return ONLY a JSON array. One output object per input subtopic.
Each object MUST have:
- title: short section title
- content: list of 2 to 4 short teaching beats
- full_coverage_points: list of 3 to 6 concise coverage points
- equations: list of plain-text equations or symbols if relevant
- figure_notes: list of at most 2 short figure cues
- misconception: one likely student misunderstanding
- animation_goal: one visual teaching instruction

Rules:
- Preserve the original order.
- Cover all concepts from the input chunk.
- Keep text concise, visual, and classroom-friendly.
- Do not omit subtopics.
- Do not output Python code.
- Do not wrap the JSON in explanations.

Book context:
{context_payload}

Chunk subtopics:
{chunk_payload}
"""
        raw = self._generate_text(
            "You are Gemma acting as an expert lesson planner for animation-rich educational videos. You preserve full coverage while making each section concise and visual.",
            prompt,
            max_new_tokens=4096,
        )
        parsed = self._extract_json_payload(raw)
        if not isinstance(parsed, list) or not parsed:
            raise RuntimeError(f"Chunk {chunk_index} storyboard generation returned invalid JSON")
        if len(parsed) != len(chunk_subtopics):
            raise RuntimeError(
                f"Chunk {chunk_index} storyboard count mismatch: expected {len(chunk_subtopics)}, got {len(parsed)}"
            )
        return parsed

    def _generate_storyboard_for_book(self, data: dict[str, Any]) -> dict[str, Any]:
        subtopics = data.get("subtopics", [])
        book_context = data.get("book_context", {})
        chunks = self._chunk_subtopics(subtopics)
        compiled_subtopics: list[dict[str, Any]] = []
        for index, chunk in enumerate(chunks, start=1):
            chunk_storyboard = self._generate_storyboard_chunk(
                chunk,
                book_context,
                chunk_index=index,
                total_chunks=len(chunks),
            )
            for fallback, generated in zip(chunk, chunk_storyboard):
                merged = dict(fallback)
                if isinstance(generated, dict):
                    merged.update({key: value for key, value in generated.items() if value})
                compiled_subtopics.append(merged)

        merged_data = dict(data)
        merged_data["subtopics"] = compiled_subtopics
        return merged_data

    def _template_script_combined(self, data: dict[str, Any]) -> str:
        subtopics = data.get("subtopics", [])
        book_context = data.get("book_context", {})
        narration_segments = []

        script_parts = []
        script_parts.append("from manim import *")
        script_parts.append("config.background_color = BLACK")
        script_parts.append("")
        script_parts.append("class MainScene(Scene):")
        script_parts.append("    def fit_block(self, mob, top=0.8, bottom=0.6, side=0.7):")
        script_parts.append("        mob.scale_to_fit_width(config.frame_width - 2 * side)")
        script_parts.append("        max_height = config.frame_height - top - bottom")
        script_parts.append("        if mob.height > max_height:")
        script_parts.append("            mob.scale_to_fit_height(max_height)")
        script_parts.append("        return mob")
        script_parts.append("")
        script_parts.append("    def frame_paragraph(self, text, font_size=30, color=WHITE):")
        script_parts.append("        block = Paragraph(text, alignment='left', line_spacing=1.05, font_size=font_size, color=color)")
        script_parts.append("        return self.fit_block(block)")
        script_parts.append("")
        script_parts.append("    def make_visual_panel(self, title, body, color=BLUE_E):")
        script_parts.append("        box = RoundedRectangle(corner_radius=0.2, width=5.8, height=2.4, stroke_color=color)")
        script_parts.append("        heading = Text(title, font_size=26, color=color).next_to(box.get_top(), DOWN, buff=0.25)")
        script_parts.append("        content = self.frame_paragraph(body, font_size=24, color=WHITE)")
        script_parts.append("        content.move_to(box.get_center())")
        script_parts.append("        return VGroup(box, heading, content)")
        script_parts.append("")
        script_parts.append("    def construct(self):")

        context_figures = book_context.get("figures", [])
        if context_figures:
            intro_caption = self._sanitize_text(context_figures[0].get("caption", "")) or "Book figure context included in the lesson."
            script_parts.append("        intro_note = self.frame_paragraph(" + json.dumps(intro_caption) + ", font_size=26, color=GREY_B)")
            script_parts.append("        intro_note.to_edge(DOWN, buff=0.35)")
            script_parts.append("        self.play(FadeIn(intro_note))")
            script_parts.append("        self.wait(1)")
            script_parts.append("        self.play(FadeOut(intro_note))")

        for i, subtopic in enumerate(subtopics):
            title = self._sanitize_text(subtopic.get("title", f"Topic {i+1}"))
            coverage_points = self._normalize_chunks(subtopic.get("full_coverage_points", subtopic.get("content", [])), max_items=6)
            display_chunks = self._normalize_chunks(subtopic.get("content", coverage_points), max_items=4)
            equations = [self._sanitize_text(str(eq)) for eq in (subtopic.get("equations") or [])]
            misconception = self._sanitize_text(subtopic.get("misconception", ""))
            animation_goal = self._sanitize_text(subtopic.get("animation_goal", "Use a visual transformation to explain the idea clearly."))
            figure_notes = subtopic.get("figure_notes") or []
            figure_summary = self._sanitize_text(
                " ".join(
                    f"{item.get('label', 'Figure')}: {item.get('caption', '')}"
                    for item in figure_notes[:2]
                )
            )

            narration = " ".join(
                [
                    f"Topic: {title}.",
                    *coverage_points[:3],
                    f"Animation goal: {animation_goal}.",
                    f"Common misconception: {misconception}.",
                ]
            )
            narration_segments.append(narration)

            t_line = json.dumps(title)
            c_line = json.dumps("\n".join(f"- {chunk}" for chunk in display_chunks) or "- Core explanation comes here.")
            coverage_line = json.dumps("\n".join(f"- {point}" for point in coverage_points) or "- Full chapter point coverage.")
            e_line = json.dumps(" | ".join(equations) if equations else "Key principle summary")
            m_line = json.dumps(f"Misconception: {misconception}")
            a_line = json.dumps(f"Animation cue: {animation_goal}")
            f_line = json.dumps(f"Book figure cue: {figure_summary}") if figure_summary else None

            script_parts.append(f"        # --- Subtopic {i+1}: {title} ---")
            script_parts.append(f"        title_{i} = Text({t_line}, color=WHITE, weight=BOLD, font_size=42)")
            script_parts.append(f"        title_{i}.to_edge(UP, buff=0.7)")
            script_parts.append(f"        self.play(FadeIn(title_{i}))")
            script_parts.append("")
            script_parts.append(f"        explainer_{i} = self.frame_paragraph({c_line}, font_size=28, color=WHITE)")
            script_parts.append(f"        explainer_{i}.next_to(title_{i}, DOWN, buff=0.6)")
            script_parts.append(f"        explainer_{i}.align_to(title_{i}, LEFT)")
            script_parts.append("")
            script_parts.append(f"        visual_{i} = self.make_visual_panel('Animation / Intuition', {a_line}, color=BLUE_B)")
            script_parts.append(f"        visual_{i}.next_to(explainer_{i}, DOWN, buff=0.45)")
            script_parts.append(f"        self.fit_block(visual_{i}, top=3.6, bottom=0.9)")
            script_parts.append(f"        self.play(Write(explainer_{i}))")
            script_parts.append(f"        self.play(Create(visual_{i}[0]), FadeIn(visual_{i}[1]), FadeIn(visual_{i}[2]))")
            script_parts.append("        self.wait(1.2)")
            script_parts.append("")

            script_parts.append(f"        coverage_{i} = self.frame_paragraph({coverage_line}, font_size=25, color=GREY_A)")
            script_parts.append(f"        coverage_{i}.next_to(visual_{i}, RIGHT, buff=0.45)")
            script_parts.append(f"        coverage_{i}.align_to(explainer_{i}, UP)")
            script_parts.append(f"        self.fit_block(coverage_{i}, top=1.7, bottom=0.8)")
            script_parts.append(f"        self.play(FadeIn(coverage_{i}))")

            if equations:
                script_parts.append(f"        eq_{i} = self.frame_paragraph({e_line}, font_size=24, color=YELLOW)")
                script_parts.append(f"        eq_{i}.next_to(coverage_{i}, DOWN, buff=0.35)")
                script_parts.append(f"        self.fit_block(eq_{i}, top=1.7, bottom=0.9)")
                script_parts.append(f"        self.play(FadeIn(eq_{i}))")

            if f_line:
                script_parts.append(f"        figure_{i} = self.frame_paragraph({f_line}, font_size=22, color=TEAL_A)")
                anchor = f"eq_{i}" if equations else f"coverage_{i}"
                script_parts.append(f"        figure_{i}.next_to({anchor}, DOWN, buff=0.35)")
                script_parts.append(f"        self.fit_block(figure_{i}, top=1.7, bottom=0.75)")
                script_parts.append(f"        self.play(FadeIn(figure_{i}))")

            if misconception:
                anchor = f"figure_{i}" if f_line else (f"eq_{i}" if equations else f"coverage_{i}")
                script_parts.append(f"        misc_{i} = self.frame_paragraph({m_line}, font_size=23, color=RED_B)")
                script_parts.append(f"        misc_{i}.next_to({anchor}, DOWN, buff=0.3)")
                script_parts.append(f"        self.fit_block(misc_{i}, top=1.7, bottom=0.65)")
                script_parts.append(f"        self.play(Write(misc_{i}))")

            script_parts.append(f"        focus_circle_{i} = Circle(radius=0.35, color=BLUE_A).move_to(visual_{i}[0].get_left() + RIGHT * 0.7)")
            script_parts.append(f"        moving_dot_{i} = Dot(color=BLUE_A).move_to(focus_circle_{i}.get_center())")
            script_parts.append(f"        self.play(Create(focus_circle_{i}), FadeIn(moving_dot_{i}))")
            script_parts.append(f"        self.play(moving_dot_{i}.animate.shift(RIGHT * 3.8), run_time=1.2)")
            script_parts.append(f"        self.play(moving_dot_{i}.animate.shift(LEFT * 1.4 + DOWN * 0.6), run_time=1.0)")
            script_parts.append("        self.wait(2)")

            if i < len(subtopics) - 1:
                script_parts.append("        self.play(FadeOut(*self.mobjects))")
                script_parts.append("        self.wait(0.5)")

        full_narration = " ".join(narration_segments)
        return f"# GENERATED_WITH: TEMPLATE\n# NARRATION: {full_narration}\n" + "\n".join(script_parts)

    def generate_manim_script(
        self,
        data: dict[str, Any],
        retry_feedback: str | None = None,
        attempt: int = 1,
    ) -> str:
        if self.model is None or self.tokenizer is None:
            return self._template_script_combined(data)
        if self._should_chunk_book(data):
            storyboard_data = self._generate_storyboard_for_book(data)
            return self._template_script_combined(storyboard_data)

        subtopics_str = json.dumps(data.get("subtopics", []), indent=2)
        book_context_str = json.dumps(data.get("book_context", {}), indent=2)

        prompt = f"""
Write a complete Manim Community Edition Python script for an NCERT educational video.
The video MUST cover ALL the subtopics provided below in a single sequence.
Use the local Gemma model context to write animation-rich code, not textbook dumping.

Hard requirements:
1. Output ONLY valid Python code.
2. Define exactly ONE scene class named MainScene.
3. Start the file with '# NARRATION:' followed by a single-line narration plan for the whole lesson.
4. Use a black background and keep the current readable text scale.
5. Every important book point must be covered, but split into short on-screen chunks.
5a. Cover the full chapter from start to finish. There is NO time limit, so prefer more scenes over compressed text.
6. Use animation-first teaching:
   - transformations
   - comparisons
   - motion paths
   - geometric or number-line style cues
   - simple visual metaphors
   - step-by-step reveal
7. Do NOT simply restate the textbook. Explain it with visuals while still covering the content fully.
8. Include misconception correction scenes.
9. If the chapter references a figure/image, recreate or approximate that visual using Manim shapes, labels, arrows, braces, or layout boxes.
10. ALL text must be self-contained within the frame:
    - A helper method is ALREADY DEFINED on MainScene: self.safe_paragraph(text, font_size=32, color=WHITE)
    - Use self.safe_paragraph(text) for all multi-line text blocks
    - Every Paragraph/Text block must be scaled to fit width and height
    - Never allow text to spill below the frame
    - If a concept needs more text, split it across multiple beats/scenes
11. NEVER use Tex or MathTex. Use Text or self.safe_paragraph instead. If you need math symbols, use unicode characters or plain text approximations (e.g., 1/2 instead of \frac{1}{2}). Any math-heavy content should be simplified for a LaTeX-less environment.
12. NEVER pass Python lists directly to animations like FadeOut, FadeIn, or Write.
    - Incorrect: self.play(FadeOut(list_of_mobjects))
    - Correct: self.play(FadeOut(VGroup(*list_of_mobjects))) OR self.play(*[FadeOut(m) for m in list_of_mobjects])
13. Always wrap multiple mobjects that belong together in a VGroup before using them in layout or animation.
14. Use only stable Manim Community primitives and animations such as:
    Text, Paragraph, VGroup, Group, Dot, Line, Arrow, Circle, Square, Rectangle, RoundedRectangle, Polygon, RegularPolygon, Brace, NumberLine
    FadeIn, FadeOut, Create, Write, Transform, ReplacementTransform, Indicate, Circumscribe, GrowArrow, MoveAlongPath
15. NEVER use these APIs:
    RunInAnimation, ShowCreation, get_boundary_path, boundary_path, SurroundingRectangle on raw points, always_redraw, TracedPath, UpdateFromFunc
16. If you need to highlight a coordinate on a NumberLine, create a Dot or Circle and move it to number_line.n2p(value).
17. If you need a path for MoveAlongPath, use a Line, Arc, Circle, Polygon, or a copied visible shape mobject only.
18. Keep figure/image recreations elegant but simple: page-inspired panels, labels, arrows, braces, and geometry are preferred over fragile code.

Book context:
{book_context_str}

Subtopics JSON:
{subtopics_str}
"""
        if retry_feedback:
            prompt += f"""

Retry instructions:
- This is regeneration attempt {attempt}.
- Your previous Manim script was rejected or failed to render.
- Fix the issue directly and regenerate the FULL script for the same chapter.
- Do not shorten coverage.
- Keep the same animation-first quality, but avoid the failing pattern.

Previous failure details:
{retry_feedback}
"""
        try:
            raw = self._generate_text(
                "You are Gemma acting as an expert Manim developer for children-friendly educational videos. You write animation-rich, frame-safe code and fully cover the chapter content.",
                prompt,
                max_new_tokens=6000,
            )
            script = self._extract_python(raw)
            if not script.startswith("# GENERATED_WITH:"):
                script = "# GENERATED_WITH: GEMMA\n" + script
            if "# NARRATION:" not in script:
                all_text = " ".join(
                    [
                        f"{s.get('title')}: {' '.join(self._normalize_chunks(s.get('content', []), max_items=2))} {s.get('misconception', '')}"
                        for s in data.get("subtopics", [])
                    ]
                )
                if script.startswith("# GENERATED_WITH: GEMMA\n"):
                    script = script.replace("# GENERATED_WITH: GEMMA\n", f"# GENERATED_WITH: GEMMA\n# NARRATION: {all_text}\n", 1)
                else:
                    script = f"# NARRATION: {all_text}\n" + script
            valid, reason = self._validate_generated_script(script)
            if valid:
                return script
            raise RuntimeError(f"Generated script rejected before render: {reason}")
        except Exception as exc:
            raise RuntimeError(f"Gemma script generation failed: {exc}") from exc

    def process_json_files(self) -> None:
        json_files = sorted(self.config.json_dir.glob("*.json"))
        print(f"Found {len(json_files)} JSON file(s) in {self.config.json_dir}")
        for json_file in json_files:
            script_path = self.config.scripts_dir / f"{json_file.stem}_full.py"

            data = json.loads(json_file.read_text(encoding="utf-8"))
            if not data.get("subtopics"):
                print(f"Skipping {json_file.name}: no subtopics.")
                continue

            print(f"Generating combined script for {json_file.name} ...")
            script_content = self.generate_manim_script(data)
            script_path.write_text(script_content, encoding="utf-8")
            print(f"Generated {script_path.name}")
