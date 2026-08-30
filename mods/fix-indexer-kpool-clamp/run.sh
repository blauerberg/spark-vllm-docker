#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 fix-indexer-kpool-clamp.py
