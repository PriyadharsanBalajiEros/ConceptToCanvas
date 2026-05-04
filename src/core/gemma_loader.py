from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import torch


@dataclass
class GemmaSupportStatus:
    ok: bool
    reason: str


def check_gemma_support(model_dir: Path) -> GemmaSupportStatus:
    if not model_dir.exists():
        return GemmaSupportStatus(False, f"Model directory does not exist: {model_dir}")

    try:
        import transformers
        version = getattr(transformers, "__version__", "unknown")
    except Exception as exc:
        return GemmaSupportStatus(False, f"Transformers import failed: {exc}")

    try:
        from transformers import AutoConfig

        config = AutoConfig.from_pretrained(str(model_dir), trust_remote_code=True)
        model_type = getattr(config, "model_type", "unknown")
        return GemmaSupportStatus(True, f"Gemma supported via transformers {version}, model_type={model_type}")
    except Exception as exc:
        return GemmaSupportStatus(
            False,
            f"Gemma loading is not supported in this environment. transformers={version}. Root cause: {exc}",
        )


def load_text_generation_gemma(model_dir: Path):
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(str(model_dir), trust_remote_code=True)
    try:
        from transformers import Gemma4ForConditionalGeneration

        model = Gemma4ForConditionalGeneration.from_pretrained(
            str(model_dir),
            torch_dtype=torch.bfloat16,
            device_map="auto",
            trust_remote_code=True,
        )
    except Exception:
        from transformers import AutoModelForCausalLM

        model = AutoModelForCausalLM.from_pretrained(
            str(model_dir),
            torch_dtype=torch.bfloat16,
            device_map="auto",
            trust_remote_code=True,
        )
    model.eval()
    return tokenizer, model
