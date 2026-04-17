import argparse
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
        help="Directory containing textbook PDFs",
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
        help="Enable LLM extraction (requires significant RAM/VRAM)",
    )
    parser.add_argument(
        "--use_tts",
        action="store_true",
        help="Enable TTS narration (requires compatible transformers version)",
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
        use_llm=args.use_llm,
        use_tts=args.use_tts,
    )
    config.ensure_dirs()

    print("="*60)
    print("      Project-M: Automated educational Video pipeline")
    print("="*60)
    print(f"Input   : {config.input_dir}")
    print(f"WorkDir : {config.work_dir}")
    print(f"Quality : {config.render_quality}")
    print(f"GPU     : {config.gpu_id}")
    print("-" * 60)

    try:
        from src.engines.extractor import ExtractionEngine
        from src.engines.generator import ManimGenerator
        from src.engines.renderer import RenderEngine

        print("\n[Phase 1] Extraction (PDF -> JSON)")
        extractor = ExtractionEngine(config)
        extractor.process_directory()

        print("\n[Phase 2] Generation (JSON -> Manim Script)")
        generator = ManimGenerator(config)
        generator.process_json_files()

        print("\n[Phase 3] Rendering (Script -> MP4)")
        renderer = RenderEngine(config)
        renderer.process_scripts()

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
