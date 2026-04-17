import sys
import torch
import transformers
from transformers.utils import import_utils

print(f"Python version: {sys.version}")
print(f"Torch version: {torch.__version__}")
print(f"Transformers version: {transformers.__version__}")

try:
    from transformers.utils.import_utils import is_torchcodec_available
    print("is_torchcodec_available is available")
except ImportError as e:
    print(f"is_torchcodec_available NOT available: {e}")

# Check why Gemma 4 config fails
model_dir = "/mnt/data0/priyadharsan/models/gemma-4-31b-it"
from transformers import AutoConfig
try:
    config = AutoConfig.from_pretrained(model_dir, trust_remote_code=True)
    print("AutoConfig loaded successfully")
except Exception as e:
    print(f"AutoConfig failed: {e}")
