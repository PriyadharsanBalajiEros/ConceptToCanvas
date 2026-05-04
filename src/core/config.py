from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_MODEL_DIR = Path("/mnt/data0/priyadharsan/models/gemma-4-31b-it")


def setup_cache_env(model_dir: Path) -> None:
    cache_roots = {
        "HF_HOME": model_dir / "hf_cache",
        "TORCH_HOME": model_dir / "torch_cache",
        "TTS_HOME": model_dir / "tts_cache",
        "SURYA_MODEL_CACHE_DIR": model_dir / "surya_cache",
    }
    for env_var, path in cache_roots.items():
        os.environ[env_var] = str(path)
        path.mkdir(parents=True, exist_ok=True)


@dataclass
class PipelineConfig:
    input_dir: Path
    work_dir: Path
    model_dir: Path = DEFAULT_MODEL_DIR
    gpu_id: str = "0"
    render_quality: str = "m"
    max_pdfs: int | None = None
    use_marker: bool = False
    use_llm: bool = True
    use_tts: bool = False
    allow_llm_fallback: bool = False

    @property
    def markdown_dir(self) -> Path:
        return self.work_dir / "Markdown"

    @property
    def json_dir(self) -> Path:
        return self.work_dir / "JSON"

    @property
    def scripts_dir(self) -> Path:
        return self.work_dir / "Scripts"

    @property
    def audio_dir(self) -> Path:
        return self.work_dir / "Audio"

    @property
    def videos_dir(self) -> Path:
        return self.work_dir / "Videos"

    @property
    def images_dir(self) -> Path:
        return self.work_dir / "Images"

    def ensure_dirs(self) -> None:
        self.work_dir.mkdir(parents=True, exist_ok=True)
        self.markdown_dir.mkdir(parents=True, exist_ok=True)
        self.json_dir.mkdir(parents=True, exist_ok=True)
        self.scripts_dir.mkdir(parents=True, exist_ok=True)
        self.audio_dir.mkdir(parents=True, exist_ok=True)
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)
