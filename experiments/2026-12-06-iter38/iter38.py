from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
z = np.arange(20, 81, dtype=float)
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
BG = np.concatenate([[0.0], np.logspace(-7, -3, 200)])
def fit(y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 5, 0.02):
        u = z - s
        for b in BG:
            r = rms(ly - (2 * np.log(u) + np.log1p(b * u * u)))
            if r < best[0]: best = (r, s, b)
    return best
out = {}
for name, key in (("K-alpha2", "Ka2_eV"),):
    y = np.array([D[str(int(i))][key] for i in z]) / 1000
    out[name] = fit(y)
    print(f"{name}: Z=20..80  rms {out[name][0]:.3%}  s {out[name][1]:.2f}  b {out[name][2]:.2e}")
b = out["K-alpha2"][2]
print(f"b / 2.15e-05 = {b / 2.15e-5:.2f}; gate (within 1.5): {'pass' if 1 / 1.5 <= b / 2.15e-5 <= 1.5 else 'fail'}")
