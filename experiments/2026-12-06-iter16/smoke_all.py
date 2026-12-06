"""Run every experiment script through the CLI and record exit status and time (iteration 16, 16C2)."""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

root = Path(__file__).resolve().parents[2]
names = subprocess.run([sys.executable, "-m", "seed.cli", "experiments", "list"], cwd=root, capture_output=True, text=True).stdout.split()
skip = {"2026-12-06-iter16/smoke_all"}
print(f"{'script':<52}{'exit':>6}{'seconds':>9}")
bad = 0
for n in names:
    if n in skip:
        continue
    t = time.time()
    try:
        r = subprocess.run([sys.executable, "-m", "seed.cli", "experiments", "run", n], cwd=root, capture_output=True, text=True, timeout=900)
        code = r.returncode
        tail = (r.stderr.strip().splitlines() or [""])[-1][:80] if code else ""
    except subprocess.TimeoutExpired:
        code, tail = -9, "timeout"
    bad += code != 0
    print(f"{n:<52}{code:>6}{time.time() - t:>9.0f}  {tail}", flush=True)
print(f"\n{len(names) - len(skip & set(names))} scripts, {bad} with a non-zero exit")
