#!/usr/bin/env python3
# Make FlashInfer fp8 MLA (BatchMLAPagedAttentionWrapper) usable on SM12x.
# Source: barrydeen/glm53-flash-dgx-spark (MIT), adapted for version variance.
from pathlib import Path
import sys

FI = Path("/usr/local/lib/python3.12/dist-packages/flashinfer")

# 1. mla.cuh: relax "force EFF_CTA_TILE_KV=32 for fp8" (Hopper 228KB smem
#    assumption) to "cap at 32" so smem-aware dispatch can pick 16 on GB10.
p = FI / "data/include/flashinfer/attention/mla.cuh"
s = p.read_text()
old = "    constexpr uint32_t EFF_CTA_TILE_KV = std::is_same_v<DTypeKV, __nv_fp8_e4m3> ? 32 : CTA_TILE_KV;\n"
new = "    constexpr uint32_t EFF_CTA_TILE_KV = std::is_same_v<DTypeKV, __nv_fp8_e4m3> ? (CTA_TILE_KV < 32u ? CTA_TILE_KV : 32u) : CTA_TILE_KV;\n"
n = s.count(old)
if n == 1:
    p.write_text(s.replace(old, new))
    print("[fp8-mla-sm12x] mla.cuh: fp8 tile force -> cap")
elif new in s:
    print("[fp8-mla-sm12x] mla.cuh: cap already present -> skip")
else:
    print("[fp8-mla-sm12x] mla.cuh: unknown variant; EFF/CTA lines:", file=sys.stderr)
    for i, line in enumerate(s.splitlines(), 1):
        if "EFF_CTA_TILE_KV" in line or "CTA_TILE_KV =" in line:
            print(f"  {i}: {line.rstrip()}", file=sys.stderr)
    raise SystemExit(1)

# 2. mla/_core.py: open the fp8-path capability gate to SM12x.
p = FI / "mla/_core.py"
s = p.read_text()
old = "            major, minor = get_compute_capability(self.device)\n            if major != 9:\n"
new = "            major, minor = get_compute_capability(self.device)\n            if major not in (9, 12):\n"
n = s.count(old)
if n == 1:
    p.write_text(s.replace(old, new))
    print("[fp8-mla-sm12x] _core.py: fp8 gate {9} -> {9,12}")
elif "            if major not in (9, 12):\n" in s:
    print("[fp8-mla-sm12x] _core.py: gate already opened -> skip")
else:
    raise SystemExit(f"[fp8-mla-sm12x] _core.py: gate anchor matched x{n} (expected 1)")

print("[fp8-mla-sm12x] done")
