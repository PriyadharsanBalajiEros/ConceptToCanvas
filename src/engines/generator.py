from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path
from typing import Any

import torch

from src.core.config import PipelineConfig


class ManimGenerator:
    def __init__(self, config: PipelineConfig):
        self.config = config
        self.config.ensure_dirs()
        self.tokenizer = None
        self.model = None
        self._init_llm()

    def _init_llm(self) -> None:
        if not self.config.use_llm:
            print("Script generation LLM disabled, using template Manim scripts.")
            return
        try:
            from transformers import AutoModelForCausalLM, AutoTokenizer

            if not self.config.model_dir.exists():
                print(f"Model directory {self.config.model_dir} does not exist. Skipping LLM.")
                return

            print(f"Loading script generation model from {self.config.model_dir} ...")
            self.tokenizer = AutoTokenizer.from_pretrained(str(self.config.model_dir), trust_remote_code=True)
            self.model = AutoModelForCausalLM.from_pretrained(
                str(self.config.model_dir),
                torch_dtype=torch.bfloat16,
                device_map="auto",
                trust_remote_code=True,
            )
            self.model.eval()
            print("Script generation LLM ready.")
        except Exception as exc:
            print(f"LLM unavailable, using template Manim scripts: {exc}")
            self.tokenizer = None
            self.model = None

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

    def _sanitize_text(self, text: str) -> str:
        if not isinstance(text, str):
            text = str(text)
        # Remove markdown bold/italic markers
        text = text.replace("**", "").replace("__", "").replace("*", "").replace("_", "")
        normalized = unicodedata.normalize("NFKD", text)
        normalized = normalized.encode("ascii", "ignore").decode("ascii")
        return " ".join(normalized.split())

    def _get_readable_content(self, text: str, max_sentences: int = 3) -> str:
        """Truncate content to keep it readable on one screen."""
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return " ".join(sentences[:max_sentences])

    def _template_script_combined(self, data: dict[str, Any]) -> str:
        """Generates a Manim script that cycles through all subtopics in a single video."""
        subtopics = data.get("subtopics", [])
        narration_segments = []
        
        script_parts = []
        script_parts.append("from manim import *")
        script_parts.append("import textwrap")
        script_parts.append("config.background_color = BLACK")
        script_parts.append("")
        script_parts.append("class MainScene(Scene):")
        script_parts.append("    def wrap_text(self, text, width=50):")
        script_parts.append("        return '\\n'.join(textwrap.wrap(text, width=width))")
        script_parts.append("")
        script_parts.append("    def construct(self):")
        
        for i, subtopic in enumerate(subtopics):
            title = self._sanitize_text(subtopic.get("title", f"Topic {i+1}"))
            raw_content = subtopic.get("content", "")
            # Get a reasonable amount of content
            content = self._sanitize_text(self._get_readable_content(raw_content, max_sentences=3))
            equations = [self._sanitize_text(str(eq)) for eq in (subtopic.get("equations") or [])]
            misconception = self._sanitize_text(subtopic.get("misconception", ""))
            
            narration = f"Topic: {title}. {content}. Common misconception: {misconception}"
            narration_segments.append(narration)
            
            t_line = json.dumps(title)
            c_line = json.dumps(content)
            e_line = json.dumps(" | ".join(equations) if equations else "Key Principle Summary")
            m_line = json.dumps(f"Misconception: {misconception}")
            
            script_parts.append(f"        # --- Subtopic {i+1}: {title} ---")
            script_parts.append(f"        title_{i} = Text({t_line}, color=WHITE, weight=BOLD, font_size=44)")
            script_parts.append(f"        title_{i}.to_edge(UP, buff=0.7)")
            script_parts.append(f"        self.play(FadeIn(title_{i}))")
            script_parts.append("")
            
            # Sub-elements stacking
            script_parts.append(f"        body_text_{i} = self.wrap_text({c_line}, width=60)")
            script_parts.append(f"        content_{i} = Paragraph(body_text_{i}, font_size=30, line_spacing=1.2, alignment='left')")
            script_parts.append(f"        content_{i}.next_to(title_{i}, DOWN, buff=0.8)")
            script_parts.append(f"        self.play(Write(content_{i}))")
            script_parts.append("        self.wait(2)")
            script_parts.append("")
            
            if equations or i == 0:
                script_parts.append(f"        eq_text_{i} = self.wrap_text({e_line}, width=70)")
                script_parts.append(f"        eq_{i} = Paragraph(eq_text_{i}, color=YELLOW, font_size=28, alignment='left')")
                script_parts.append(f"        eq_{i}.next_to(content_{i}, DOWN, buff=0.6)")
                script_parts.append(f"        self.play(FadeIn(eq_{i}))")
                script_parts.append("        self.wait(1)")
            
            if misconception:
                target_m = f"eq_{i}" if (equations or i==0) else f"content_{i}"
                script_parts.append(f"        m_text_{i} = self.wrap_text({m_line}, width=60)")
                script_parts.append(f"        misc_{i} = Paragraph(m_text_{i}, color=RED_B, font_size=28, alignment='left')")
                script_parts.append(f"        misc_{i}.next_to({target_m}, DOWN, buff=0.6)")
                script_parts.append(f"        self.play(Write(misc_{i}))")
                script_parts.append("        self.wait(2)")
            
            script_parts.append("        self.wait(3)")
            if i < len(subtopics) - 1:
                script_parts.append("        self.play(FadeOut(*self.mobjects))")
                script_parts.append("        self.wait(0.5)")
        
        full_narration = " ".join(narration_segments)
        return f"# NARRATION: {full_narration}\n" + "\n".join(script_parts)

    def generate_manim_script(self, data: dict[str, Any]) -> str:
        """Generates a high-quality Manim script for a whole PDF content."""
        if self.model is None or self.tokenizer is None:
            return self._template_script_combined(data)

        # For the LLM, we ask for a script that handles ALL subtopics in sequence
        subtopics_str = json.dumps(data.get("subtopics", []), indent=2)
        
        prompt = f"""
Write a complete Manim Community Edition Python script for an NCERT educational video.
The video MUST cover ALL the subtopics provided below in a single sequence.

Requirements:
1. Output ONLY valid Python code.
2. Define exactly ONE scene class named MainScene.
3. Use a black background.
4. The script should cycle through each subtopic:
   a. Show title (top)
   b. Animate core explanation (center-ish)
   c. Show equations or visual examples
   d. Address the misconception (bottom-ish)
   e. Clear the screen (FadeOut) before moving to the NEXT subtopic.
5. Use Paragraph instead of Text for long text to ensure it fits the screen width. 
   Apply .scale_to_fit_width(config.frame_width - 2) to ensure it never goes off-screen.
6. Start the file with a comment '# NARRATION: <full spoken script for all subtopics>'.

Subtopics JSON:
{subtopics_str}
"""
        try:
            raw = self._generate_text(
                "You are an expert Manim developer. You specialize in educational animations. You ensure text always fits the screen.",
                prompt,
                max_new_tokens=6000,
            )
            script = self._extract_python(raw)
            if "class MainScene" in script:
                # Prepend narration if LLM forgot or we want to ensure it's there
                if not script.startswith("# NARRATION:"):
                    all_text = " ".join([f"{s.get('title')}: {s.get('content')} {s.get('misconception')}" for s in data.get("subtopics", [])])
                    script = f"# NARRATION: {all_text}\n" + script
                return script
        except Exception as exc:
            print(f"LLM script generation failed, using template: {exc}")
        
        return self._template_script_combined(data)

    def process_json_files(self) -> None:
        json_files = sorted(self.config.json_dir.glob("*.json"))
        print(f"Found {len(json_files)} JSON file(s) in {self.config.json_dir}")
        for json_file in json_files:
            script_path = self.config.scripts_dir / f"{json_file.stem}_full.py"
            if script_path.exists():
                print(f"Skipping {script_path.name} (already generated)")
                continue

            data = json.loads(json_file.read_text(encoding="utf-8"))
            if not data.get("subtopics"):
                print(f"Skipping {json_file.name}: no subtopics.")
                continue

            print(f"Generating combined script for {json_file.name} ...")
            script_content = self.generate_manim_script(data)
            script_path.write_text(script_content, encoding="utf-8")
            print(f"Generated {script_path.name}")
