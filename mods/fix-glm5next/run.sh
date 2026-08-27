#!/bin/bash
set -euo pipefail

patch -p1 -d /usr/local/lib/python3.12/dist-packages/vllm/ < glm5next.patch
patch -p1 -d /usr/local/lib/python3.12/dist-packages/vllm/ < flashinfer_mla_sparse_sm120.patch

