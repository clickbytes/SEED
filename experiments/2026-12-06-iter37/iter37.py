from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
z = np.arange(20, 81, dtype=float)
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
BG = np.concatenate([[0.0], np.logspace(-7, -3, 100)])
def fit(x, y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 3, 0.05):
        u = x - s
        for b in BG:
            r = rms(ly - (2 * np.log(u) + np.log1p(b * u * u)))
            if r < best[0]: best = (r, s, b)
    return best
rng = np.random.default_rng(20261237)
ok = True
for name, key in (("K-alpha1", "Ka1_eV"), ("K-beta1", "Kb1_eV")):
    y = np.array([D[str(int(i))][key] for i in z]) / 1000
    bs = []
    for _ in range(30):
        idx = np.sort(rng.choice(len(z), len(z) // 2, replace=False))
        bs.append(fit(z[idx], y[idx])[2])
    bs = np.array(bs); bs = bs[bs > 0]
    lo, hi = np.percentile(bs, [5, 95])
    print(f"{name}: b 5th..95th percentile {lo:.2e} .. {hi:.2e}; ratio {hi / lo:.2f}; median {np.median(bs):.2e}; zeros dropped {30 - len(bs)}")
    ok &= hi / lo <= 2
print(f"gate (both ranges within a factor 2): {'pass' if ok else 'fail'}")
