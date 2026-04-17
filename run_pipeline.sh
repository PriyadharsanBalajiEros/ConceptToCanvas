#!/bin/bash

# Project-M Run Script
# Usage: ./run_pipeline.sh <input_dir> [gpu_id] [quality]

INPUT_DIR=${1:-"/mnt/data0/priyadharsan/Week19/Project-M/Storage/C6/Maths"}
GPU_ID=${2:-"0"}
QUALITY=${3:-"m"}
WORK_DIR="/mnt/data0/priyadharsan/Week19/ProjectM-Clone/WorkDir_Production"

# Activate environment
# source /home/priyadharsan/anaconda3/bin/activate ProjectM_Stable
# Using conda activate directly if possible
eval "$(conda shell.bash hook)"
conda activate ProjectM_Stable

echo "Running Project-M Pipeline..."
python main.py \
    --input_dir "$INPUT_DIR" \
    --gpu_id "$GPU_ID" \
    --render_quality "$QUALITY" \
    --work_dir "$WORK_DIR"
