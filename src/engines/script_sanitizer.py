from __future__ import annotations

import ast
import re
from pathlib import Path

from src.core.config import PipelineConfig


class ScriptSanitizer:
    def __init__(self, config: PipelineConfig):
        self.config = config

    def _assert_no_banned_patterns(self, script: str, path: Path) -> None:
        banned_patterns = [
            r"\bRunInAnimation\(",
            r"\bShowCreation\(",
            r"\.get_boundary_path\(",
            r"\.boundary_path\b",
            r"\balways_redraw\(",
            r"\bTracedPath\(",
            r"\bUpdateFromFunc\(",
            r"SurroundingRectangle\([^\n]*\.n2p\(",
        ]
        hits = [pattern for pattern in banned_patterns if re.search(pattern, script)]
        if hits:
            raise RuntimeError(
                f"Sanitized script still contains banned Manim patterns in {path.name}: {hits}"
            )

    def _repair_text(self, text: str) -> str:
        repairs = [
            (r"RunInAnimation\(([^)]+)\)", r"FadeIn(\1)"),
            (r"ShowCreation\(([^)]+)\)", r"Create(\1)"),
            (
                r"(\w+)\s*=\s*SurroundingRectangle\(([^,]+?\.n2p\([^)]+\))([^)]*)\)",
                r"\1 = Circle(radius=0.28, color=YELLOW, stroke_width=4).move_to(\2)",
            ),
            (r"(\w+)\.get_boundary_path\(\)", r"\1.copy()"),
            (r"(\w+)\.boundary_path", r"\1.copy()"),
            (r"\.set_width\(", r".scale_to_fit_width("),
            (r"\balways_redraw\(([^)]+)\)", r"\1"),
        ]
        fixed = text
        for pattern, replacement in repairs:
            fixed = re.sub(pattern, replacement, fixed)

        # 0. Compatibility Layer for LaTeX-less environments
        if "class SafeMathTex" not in fixed:
            compat = (
                "\nimport shutil\n"
                "from manim import MathTex, Tex, Text, DecimalNumber, NumberLine\n"
                "class SafeMathTex(Text):\n"
                "    def __init__(self, *args, **kwargs):\n"
                "        t = args[0] if args else ''\n"
                "        import re\n"
                "        t = re.sub(r'\\\\frac\\{([^}]+)\\}\\{([^}]+)\\}', r'\\1/\\2', t)\n"
                "        t = re.sub(r'\\\\[a-zA-Z]+', '', t)\n"
                "        t = t.replace('{', '').replace('}', '')\n"
                "        super().__init__(t, **{k: v for k, v in kwargs.items() if k not in ['tex_template', 'tex_environment']})\n"
                "\n"
                "def wrap_tex(cls):\n"
                "    old_init = cls.__init__\n"
                "    def new_init(self, *args, **kwargs):\n"
                "        try:\n"
                "            old_init(self, *args, **kwargs)\n"
                "        except Exception:\n"
                "            SafeMathTex.__init__(self, *args, **kwargs)\n"
                "    cls.__init__ = new_init\n"
                "\n"
                "if not shutil.which('latex'):\n"
                "    MathTex = SafeMathTex\n"
                "    Tex = SafeMathTex\n"
                "    _old_nl = NumberLine.__init__\n"
                "    def _new_nl(self, *args, **kwargs):\n"
                "        kwargs['label_constructor'] = Text\n"
                "        _old_nl(self, *args, **kwargs)\n"
                "    NumberLine.__init__ = _new_nl\n"
                "else:\n"
                "    wrap_tex(MathTex)\n"
                "    wrap_tex(Tex)\n\n"
            )
            fixed = fixed.replace("from manim import *", f"from manim import *{compat}", 1)

        # 1. Remove local safe_paragraph definitions (those inside methods)
        lines = fixed.splitlines()
        new_lines = []
        skip_until_indent = None
        for line in lines:
            if skip_until_indent is not None:
                if not line.strip():
                    new_lines.append(line) # Keep empty lines
                    continue
                match = re.match(r"^([ \t]*)", line)
                current_indent = len(match.group(1)) if match else 0
                if current_indent > skip_until_indent:
                    continue
                else:
                    skip_until_indent = None
            
            # Check for def safe_paragraph indented (likely inside construct)
            match = re.match(r"^([ \t]+)def safe_paragraph\(", line)
            if match:
                skip_until_indent = len(match.group(1))
                continue
            new_lines.append(line)
        fixed = "\n".join(new_lines)

        # 2. Inject class-level safe_paragraph if missing
        if "def safe_paragraph(self," not in fixed and "class MainScene(Scene):" in fixed:
            helper = (
                "\n    def safe_paragraph(self, text, font_size=30, color=WHITE, width_margin=1.0, top_margin=0.8, bottom_margin=0.8):\n"
                "        p = Paragraph(text, alignment='left', line_spacing=1.0, font_size=font_size, color=color)\n"
                "        p.scale_to_fit_width(config.frame_width - width_margin)\n"
                "        max_height = config.frame_height - top_margin - bottom_margin\n"
                "        if p.height > max_height:\n"
                "            p.scale_to_fit_height(max_height)\n"
                "        return p\n\n"
                "    def construct(self):\n"
            )
            pattern = r"class MainScene\(Scene\):\s*def construct\(self\):"
            if re.search(pattern, fixed):
                fixed = re.sub(pattern, f"class MainScene(Scene):\n{helper}", fixed, count=1)
            else:
                fixed = fixed.replace("class MainScene(Scene):\n    def construct(self):\n", f"class MainScene(Scene):\n{helper}", 1)

        # 3. Force self.safe_paragraph calls
        fixed = re.sub(r"(?<![\.\w])safe_paragraph\(", "self.safe_paragraph(", fixed)
        # Clean up in case we accidentally did def self.safe_paragraph
        fixed = fixed.replace("def self.safe_paragraph(", "def safe_paragraph(")
        return fixed

    def sanitize_file(self, path: Path) -> bool:
        original = path.read_text(encoding="utf-8")
        repaired = self._repair_text(original)
        try:
            ast.parse(repaired)
        except Exception as exc:
            raise RuntimeError(f"Sanitized script {path.name} is not valid Python: {exc}") from exc
        self._assert_no_banned_patterns(repaired, path)

        if repaired != original:
            path.write_text(repaired, encoding="utf-8")
            return True
        return False

    def sanitize_all(self) -> None:
        patched = 0
        for path in sorted(self.config.scripts_dir.glob("*_full.py")):
            try:
                if self.sanitize_file(path):
                    patched += 1
                    print(f"Sanitized {path.name}")
            except Exception as exc:
                raise RuntimeError(f"Sanitizer failed for {path.name}: {exc}") from exc
        print(f"Script sanitization complete. Patched {patched} script(s).")
