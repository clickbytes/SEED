from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
def win(lo, hi):
    z = np.arange(lo, hi + 1, dtype=float)
    return z, np.array([D[str(int(i))]["Ka1_eV"] for i in z]) / 1000
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
BG = np.concatenate([[0.0], np.logspace(-7, -3, 200)])
def rel(x, y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 3, 0.02):
        u = x - s
        for b in BG:
            r = rms(ly - (2 * np.log(u) + np.log1p(b * u * u)))
            if r < best[0]: best = (r, s, b)
    return best
bs = []
for lo, hi in ((12, 30), (31, 45), (46, 60), (61, 80), (12, 80)):
    x, y = win(lo, hi); r, s, b = rel(x, y)
    print(f"{lo:>3}-{hi:<5} rms {r:.3%}  s {s:.2f}  b {b:.2e}")
    if hi < 80 or lo > 12: bs.append(b)
bs = [b for b in bs if b > 0]
print(f"\nper-window b: {['%.1e' % b for b in bs]}; max/min = {max(bs) / min(bs):.1f}" if bs else "no positive b")
