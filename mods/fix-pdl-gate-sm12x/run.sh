#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 fix-pdl-gate-sm12x.py
