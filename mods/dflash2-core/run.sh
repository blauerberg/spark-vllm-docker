#!/bin/bash
set -euo pipefail
VLLM_DIR="${VLLM_DIR:-/usr/local/lib/python3.12/dist-packages/vllm}"
cd "$(dirname "$0")"
mkdir -p "$VLLM_DIR/v1/worker/gpu/spec_decode/dflash2"
cp files/model_executor/models/qwen3_dflash2.py \
   "$VLLM_DIR/model_executor/models/qwen3_dflash2.py"
cp files/v1/worker/gpu/spec_decode/dflash2/__init__.py \
   files/v1/worker/gpu/spec_decode/dflash2/speculator.py \
   "$VLLM_DIR/v1/worker/gpu/spec_decode/dflash2/"
for p in *.patch; do
  echo "dry-run $p"
  patch -p1 -d "$VLLM_DIR" --dry-run < "$p" || { echo "DRY-RUN FAILED: $p"; exit 1; }
done
for p in *.patch; do
  echo "applying $p"
  patch -p1 -d "$VLLM_DIR" < "$p"
done
