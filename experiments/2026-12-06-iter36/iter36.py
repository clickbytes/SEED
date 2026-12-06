from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
z = np.array([int(k) for k in D if "Lb1_eV" in D[k]], dtype=float)
y = np.array([D[str(int(i))]["Lb1_eV"] for i in z]) / 1000
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
BG = np.concatenate([[0.0], np.logspace(-7, -3, 200)])
ly = np.log(y); best = (9, 0, 0)
for s in np.arange(0, 15, 0.05):
    u = z - s
    for b in BG:
        r = rms(ly - (2 * np.log(u) + np.log1p(b * u * u)))
        if r < best[0]: best = (r, s, b)
print(f"L-beta1, Z = {int(z.min())}..{int(z.max())} ({len(z)} points): rms {best[0]:.3%}  s {best[1]:.2f}  b {best[2]:.2e}")
# free-exponent comparison
bp = (9, 0, 0)
for s in np.arange(0, 15, 0.1):
    for p in np.arange(1.5, 2.6, 0.01):
        r = rms(ly - p * np.log(z - s))
        if r < bp[0]: bp = (r, s, p)
print(f"free power law: rms {bp[0]:.3%}  s {bp[1]:.2f}  p {bp[2]:.2f}")
b = best[2]
dL, dK = abs(np.log(b / 6.75e-6)), abs(np.log(b / 2.2e-5))
print(f"b = {b:.2e}; |log(b/6.75e-06)| = {dL:.2f}; |log(b/2.2e-05)| = {dK:.2f}")
print(f"gate (closer to L-alpha value and within factor 2): {'pass' if dL < dK and dL < np.log(2) else 'fail'}")
