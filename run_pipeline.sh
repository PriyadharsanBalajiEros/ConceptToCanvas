#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="/mnt/data0/priyadharsan/Week20/ProjectM-V1-C12"
PYTHON_BIN="/mnt/data0/anaconda_dir/miniconda3/envs/ProjectM_Stable/bin/python"
MODEL_DIR="/mnt/data0/priyadharsan/models/gemma-4-31b-it"

INPUT_DIR="${1:-/mnt/data0/priyadharsan/Week19/Project-M/Storage/C12/Maths/Class_12_Mathematics_English_Volume_1_2025_Edition-www.tntextbooks.in.pdf}"
GPU_ID="${2:-0}"
QUALITY="${3:-m}"
WORK_DIR="${4:-$PROJECT_ROOT/WorkDir_C12_FreshRun}"

echo "Running ProjectM-V1-C12"
echo "  Input Path: $INPUT_DIR"
echo "  GPU ID    : $GPU_ID"
echo "  Quality   : $QUALITY"
echo "  Work Dir  : $WORK_DIR"
echo "  Model Dir : $MODEL_DIR"
echo "  Gemma Fallback : disabled"

exec "$PYTHON_BIN" "$PROJECT_ROOT/main.py" \
    --input_dir "$INPUT_DIR" \
    --gpu_id "$GPU_ID" \
    --render_quality "$QUALITY" \
    --work_dir "$WORK_DIR" \
    --model_dir "$MODEL_DIR" \
    --max_script_attempts 4
