import argparse
import json
import os
import sys
import traceback
from pathlib import Path

# Add src to sys.path
sys.path.append(str(Path(__file__).resolve().parent))

from src.core.config import DEFAULT_MODEL_DIR, PipelineConfig, setup_cache_env


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Project-M: Automated NCERT educational video pipeline (Optimized)"
    )
    parser.add_argument(
        "--input_dir",
        type=Path,
        required=True,
        help="Path to a textbook PDF or a directory containing textbook PDFs",
    )
    parser.add_argument(
        "--work_dir",
        type=Path,
        default=Path(__file__).resolve().parent / "WorkDir",
        help="Directory for all generated artifacts",
    )
    parser.add_argument(
        "--model_dir",
        type=Path,
        default=DEFAULT_MODEL_DIR,
        help="Local Hugging Face model directory",
    )
    parser.add_argument(
        "--gpu_id",
        type=str,
        default="0",
        help="GPU id exposed through CUDA_VISIBLE_DEVICES",
    )
    parser.add_argument(
        "--render_quality",
        type=str,
        default="m",
        choices=["l", "m", "h", "p", "k"],
        help="Manim quality preset (l=480p, m=720p, h=1080p)",
    )
    parser.add_argument(
        "--max_pdfs",
        type=int,
        default=None,
        help="Optional limit for test runs",
    )
    parser.add_argument(
        "--use_llm",
        action="store_true",
        default=True,
        help="Use Gemma for extraction and Manim script generation",
    )
    parser.add_argument(
        "--disable_llm",
        action="store_true",
        help="Disable Gemma and fall back to templates",
    )
    parser.add_argument(
        "--allow_llm_fallback",
        action="store_true",
        help="Allow fallback behavior if Gemma cannot load",
    )
    parser.add_argument(
        "--disable_marker",
        action="store_true",
        help="Disable Marker image-aware PDF parsing and use plain-text fallback",
    )
    parser.add_argument(
        "--use_tts",
        action="store_true",
        help="Enable TTS narration (requires compatible transformers version)",
    )
    parser.add_argument(
        "--max_script_attempts",
        type=int,
        default=3,
        help="Maximum Gemma regeneration attempts per PDF if a script is rejected or fails to render",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()

    # Set GPU and Cache
    os.environ["CUDA_VISIBLE_DEVICES"] = args.gpu_id
    setup_cache_env(args.model_dir)

    config = PipelineConfig(
        input_dir=args.input_dir.resolve(),
        work_dir=args.work_dir.resolve(),
        model_dir=args.model_dir.resolve(),
        gpu_id=args.gpu_id,
        render_quality=args.render_quality,
        max_pdfs=args.max_pdfs,
        use_marker=not args.disable_marker,
        use_llm=args.use_llm and not args.disable_llm,
        use_tts=args.use_tts,
        allow_llm_fallback=args.allow_llm_fallback,
    )
    config.ensure_dirs()

    print("="*60)
    print("      Project-M: Automated educational Video pipeline")
    print("="*60)
    print(f"Input   : {config.input_dir}")
    print(f"WorkDir : {config.work_dir}")
    print(f"Quality : {config.render_quality}")
    print(f"GPU     : {config.gpu_id}")
    print(f"Marker  : {'enabled' if config.use_marker else 'disabled'}")
    print(f"Gemma   : {'enabled' if config.use_llm else 'disabled'}")
    print(f"Model   : {config.model_dir}")
    print(f"Fallback: {'allowed' if config.allow_llm_fallback else 'disabled'}")
    print("-" * 60)

    try:
        from src.engines.extractor import ExtractionEngine
        from src.engines.generator import ManimGenerator
        from src.engines.renderer import RenderEngine
        from src.engines.script_sanitizer import ScriptSanitizer
        from src.core.gemma_loader import check_gemma_support

        if config.use_llm:
            support = check_gemma_support(config.model_dir)
            print(f"[Gemma Check] {support.reason}")
            if not support.ok and not config.allow_llm_fallback:
                raise RuntimeError(
                    "Gemma is enabled but this environment cannot load the local gemma-4-31b-it model. "
                    "Fix the Transformers environment or rerun with --allow_llm_fallback."
                )

        print("\n[Phase 1] Extraction (PDF -> JSON)")
        extractor = ExtractionEngine(config)
        extractor.process_directory()

        print("\n[Phase 2-3] Generation, Validation, and Rendering")
        generator = ManimGenerator(config)
        sanitizer = ScriptSanitizer(config)
        renderer = RenderEngine(config)

        json_files = sorted(config.json_dir.glob("*.json"))
        print(f"Found {len(json_files)} JSON file(s) in {config.json_dir}")
        for json_file in json_files:
            script_path = config.scripts_dir / f"{json_file.stem}_full.py"
            data = json.loads(json_file.read_text(encoding="utf-8"))
            if not data.get("subtopics"):
                print(f"Skipping {json_file.name}: no subtopics.")
                continue

            feedback = None
            success = False
            for attempt in range(1, args.max_script_attempts + 1):
                print(f"\n[{json_file.name}] Attempt {attempt}/{args.max_script_attempts}")
                try:
                    script_content = generator.generate_manim_script(
                        data,
                        retry_feedback=feedback,
                        attempt=attempt,
                    )
                    script_path.write_text(script_content, encoding="utf-8")
                    sanitizer.sanitize_file(script_path)
                    renderer.process_script(script_path)
                    success = True
                    break
                except Exception as exc:
                    feedback = str(exc)
                    print(f"[Retry Trigger] {feedback}")

            if not success:
                raise RuntimeError(
                    f"Failed to generate a valid renderable script for {json_file.name} "
                    f"after {args.max_script_attempts} attempts."
                )

        for folder in ["videos", "images", "Tex", "texts"]:
            folder_path = config.videos_dir / folder
            if folder_path.exists() and folder_path.is_dir():
                import shutil

                print(f"Cleaning up intermediate folder: {folder}")
                shutil.rmtree(folder_path, ignore_errors=True)

        print("\n" + "="*60)
        print("Pipeline execution complete.")
        print("="*60)
        return 0
    except Exception as exc:
        print(f"\n[CRITICAL] Pipeline failed: {exc}")
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
