#!/usr/bin/env python3
# Gate PDL off on SM12x: races on KDA state kernels (read-before-store).
# Source: barrydeen/glm53-flash-dgx-spark (MIT).
from pathlib import Path

p = Path("/usr/local/lib/python3.12/dist-packages/vllm/platforms/cuda.py")
s = p.read_text()
old = """    @classmethod
    def is_arch_support_pdl(cls) -> bool:
        try:
            device = torch.cuda.current_device()
            major, _ = torch.cuda.get_device_capability(device)
        except Exception:
            return False
        return major >= 9
"""
new = old.replace("        return major >= 9\n",
                  "        # PDL is unvalidated on SM12x and races there.\n"
                  "        return major in (9, 10)\n")
n = s.count(old)
if n == 1:
    p.write_text(s.replace(old, new))
    print("[pdl-gate-sm12x] PDL gated off on SM12x")
elif new in s:
    print("[pdl-gate-sm12x] already applied -> skip")
else:
    raise SystemExit(f"[pdl-gate-sm12x] anchor matched x{n} (expected 1)")
