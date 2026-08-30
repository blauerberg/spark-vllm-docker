#!/bin/bash
set -euo pipefail
VLLM_DIR="${VLLM_DIR:-/usr/local/lib/python3.12/dist-packages/vllm}"
cd "$(dirname "$0")"
for p in *.patch; do
  echo "dry-run $p"
  patch -p1 -d "$VLLM_DIR" --dry-run < "$p" || { echo "DRY-RUN FAILED: $p"; exit 1; }
done
for p in *.patch; do
  echo "applying $p"
  patch -p1 -d "$VLLM_DIR" < "$p"
done
