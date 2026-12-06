"""Iteration 31: Moseley free-shift fit in Z windows, K-alpha1 from xraydb."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]


def window(lo, hi):
    z = np.arange(lo, hi + 1, dtype=float)
    return z, np.array([D[str(int(i))]["Ka1_eV"] for i in z]) / 1000


def fit(x, y):
    ly = np.log(y); best = (9, 0, 0)
    for s in np.arange(0, 4.0, 0.01):
        if (x - s <= 0).any():
            continue
        lx = np.log(x - s)
        for p in np.arange(1.8, 2.6, 0.005):
            r = ly - p * lx
            rms = np.sqrt(np.mean((r - r.mean()) ** 2))
            if rms < best[0]:
                best = (rms, s, p)
    return best


def rms_at(x, y, s, p):
    r = np.log(y) - p * np.log(x - s)
    return float(np.sqrt(np.mean((r - r.mean()) ** 2)))


print(f"{'window':<10}{'s':>7}{'p':>8}{'rms':>9}{'textbook rms':>14}{'ratio':>8}{'p=2: best s':>13}")
ps, ratios = [], []
for lo, hi in ((12, 30), (31, 45), (46, 60), (61, 80)):
    x, y = window(lo, hi)
    rms, s, p = fit(x, y)
    t = rms_at(x, y, 1, 2)
    s2 = min((rms_at(x, y, s_, 2), s_) for s_ in np.arange(0, 4, 0.01) if (x - s_ > 0).all())[1]
    ps.append(p); ratios.append(t / rms)
    print(f"{lo:>3}-{hi:<6}{s:>7.2f}{p:>8.3f}{rms:>9.3%}{t:>14.3%}{t / rms:>8.1f}{s2:>13.2f}")
print(f"\np first window {ps[0]:.3f}, last window {ps[-1]:.3f}; change {ps[-1] - ps[0]:+.3f}; min textbook/best ratio {min(ratios):.1f}")
print(f"prediction (|change| > 0.05 and textbook above 10x in every window): {'confirmed' if abs(ps[-1] - ps[0]) > 0.05 and min(ratios) > 10 else 'violated'}")
