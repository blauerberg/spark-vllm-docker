#!/bin/bash
set -euo pipefail
pip install --no-deps --force-reinstall flashinfer-python==0.6.18
export FLASHINFER_DISABLE_VERSION_CHECK=1
python3 - <<'PY'
from flashinfer import __version__ as v
import inspect
from flashinfer.mla import BatchMLAPagedAttentionWrapper as W
sig = inspect.signature(W.run)
assert "ckv_scale_arr" in sig.parameters, f"flashinfer {v}: ckv_scale_arr missing"
print(f"flashinfer {v}: ckv_scale_arr OK")
PY
rm -rf /root/.cache/flashinfer 2>/dev/null || true
