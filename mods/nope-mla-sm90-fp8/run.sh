#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 fix-flashinfer-fp8-mla-sm12x.py
rm -rf /root/.cache/flashinfer 2>/dev/null || true
