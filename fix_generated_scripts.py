import re
from pathlib import Path


ROOT = Path("/mnt/data0/priyadharsan/Week19/ProjectM-V1")


def repair_script(text: str) -> str:
    repairs = [
        (r"RunInAnimation\(([^)]+)\)", r"FadeIn(\1)"),
        (
            r"(\w+)\s*=\s*SurroundingRectangle\(([^,]+?\.n2p\([^)]+\))([^)]*)\)",
            r"\1 = Circle(radius=0.28, color=YELLOW, stroke_width=4).move_to(\2)",
        ),
        (r"(\w+)\.get_boundary_path\(\)", r"\1.copy()"),
        (r"(\w+)\.boundary_path", r"\1.copy()"),
        (r"\.set_width\(", r".scale_to_fit_width("),
    ]
    fixed = text
    for pattern, replacement in repairs:
        fixed = re.sub(pattern, replacement, fixed)

    if "def safe_paragraph(self," not in fixed and "class MainScene(Scene):" in fixed:
        helper = (
            "\nclass MainScene(Scene):\n"
            "    def safe_paragraph(self, text, font_size=30, color=WHITE, width_margin=1.0, top_margin=0.8, bottom_margin=0.8):\n"
            "        p = Paragraph(text, alignment='left', line_spacing=1.0, font_size=font_size, color=color)\n"
            "        p.scale_to_fit_width(config.frame_width - width_margin)\n"
            "        max_height = config.frame_height - top_margin - bottom_margin\n"
            "        if p.height > max_height:\n"
            "            p.scale_to_fit_height(max_height)\n"
            "        return p\n\n"
            "    def construct(self):\n"
        )
        # Replace the standard construct definition with our helper + construct
        fixed = fixed.replace("class MainScene(Scene):\n    def construct(self):\n", helper, 1)
        # Also handle cases with different spacing
        fixed = fixed.replace("class MainScene(Scene):\n\n    def construct(self):\n", helper, 1)

    # Remove local safe_paragraph definitions that Gemma often puts inside construct
    fixed = re.sub(
        r"[ \t]+def safe_paragraph\(.*?\):.*?\n([ \t]+.*?\n)*?[ \t]+return p\n?",
        "",
        fixed,
        flags=re.DOTALL,
    )

    # Force self.safe_paragraph calls
    fixed = re.sub(r"(?<![\.\w])safe_paragraph\(", "self.safe_paragraph(", fixed)
    # Clean up in case we accidentally did def self.safe_paragraph
    fixed = fixed.replace("def self.safe_paragraph(", "def safe_paragraph(")
    return fixed


def main() -> None:
    import sys

    work_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "WorkDir_V1_LaTeX"
    scripts_dir = work_dir / "Scripts"
    for path in sorted(scripts_dir.glob("*_full.py")):
        original = path.read_text(encoding="utf-8")
        fixed = repair_script(original)
        if fixed != original:
            path.write_text(fixed, encoding="utf-8")
            print(f"patched {path.name}")


if __name__ == "__main__":
    main()
