from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
BG = np.concatenate([[0.0], np.logspace(-7, -3, 200)])
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
def logE(key, lo, hi):
    z = np.arange(lo, hi + 1, dtype=float)
    return z, np.log(np.array([D[str(int(i))][key] for i in z]) / 1000)
ok = True
for name, key in (("K-alpha1", "Ka1_eV"), ("K-beta1", "Kb1_eV")):
    z, ly = logE(key, 51, 80); zt, lt = logE(key, 20, 50)
    best = (9, 0, 0)
    for s in np.arange(0, 3, 0.02):
        for b in BG:
            r = rms(ly - (2 * np.log(z - s) + np.log1p(b * (z - s) ** 2)))
            if r < best[0]: best = (r, s, b)
    _, s, b = best
    A = np.mean(ly - (2 * np.log(z - s) + np.log1p(b * (z - s) ** 2)))
    pred = A + 2 * np.log(zt - s) + np.log1p(b * (zt - s) ** 2)
    out_rel = float(np.sqrt(np.mean((lt - pred) ** 2)))
    bp = (9, 0, 0)
    for s2 in np.arange(0, 3, 0.05):
        for p in np.arange(1.8, 2.6, 0.01):
            r = rms(ly - p * np.log(z - s2))
            if r < bp[0]: bp = (r, s2, p)
    _, s2, p = bp
    A2 = np.mean(ly - p * np.log(z - s2))
    out_pow = float(np.sqrt(np.mean((lt - (A2 + p * np.log(zt - s2))) ** 2)))
    print(f"{name}: train 51..80; out-of-sample 20..50 rms: relativistic {out_rel:.3%} (s {s:.2f}, b {b:.1e}), power law {out_pow:.3%} (s {s2:.2f}, p {p:.2f})")
    ok &= out_rel < 0.005 and out_rel < out_pow
print(f"gate (relativistic below 0.5% and below power law, both lines): {'pass' if ok else 'fail'}")
