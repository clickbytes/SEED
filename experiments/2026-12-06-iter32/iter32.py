from __future__ import annotations
import json
from pathlib import Path
import numpy as np
D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
def win(lo, hi):
    z = np.arange(lo, hi + 1, dtype=float)
    return z, np.array([D[str(int(i))]["Ka1_eV"] for i in z]) / 1000
def rms(r): return float(np.sqrt(np.mean((r - r.mean()) ** 2)))
def power(x, y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 4, 0.02):
        lx = np.log(x - s)
        for p in np.arange(1.8, 2.6, 0.01):
            r = rms(ly - p * lx)
            if r < best[0]: best = (r, s, p)
    return best
def rel(x, y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 4, 0.02):
        for b in np.arange(0, 2e-3, 2e-5):
            u = x - s
            r = rms(ly - (2 * np.log(u) + np.log1p(b * u * u)))
            if r < best[0]: best = (r, s, b)
    return best
print(f"{'window':<9}{'power rms':>10}{'(s,p)':>16}{'relativistic rms':>18}{'(s,b)':>18}")
res = {}
for lo, hi in ((12, 30), (31, 45), (46, 60), (61, 80), (12, 80)):
    x, y = win(lo, hi); a = power(x, y); b = rel(x, y); res[(lo, hi)] = (a[0], b[0])
    print(f"{lo:>3}-{hi:<5}{a[0]:>10.3%}{'(%.2f, %.2f)' % (a[1], a[2]):>16}{b[0]:>18.3%}{'(%.2f, %.1e)' % (b[1], b[2]):>18}")
a, b = res[(12, 80)]
print(f"\nfull range: power {a:.3%}, relativistic {b:.3%}; gate (relativistic lower and below 0.1%): {'pass' if b < a and b < 0.001 else 'fail'}")
