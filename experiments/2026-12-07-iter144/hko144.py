"""Iteration 144: bare Higgs mass condition of Hamada, Kawai, Oda (arXiv 1210.2538, eq. 14, 15). Plan: docs/iterations/iter-144.md."""
from __future__ import annotations
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r  # noqa: E402
MU0, MPL, STEPS = 173.34, 1.22e19, 600
G1_0, G2_0 = math.sqrt(5 / 3) * 0.35830, 0.64779

def start(Mt, Mh, a3=0.1180):
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    return np.array(r.couplings(G1_0, G2_0, g3, yt, lam), dtype=float)

def flow(x0):
    x = np.array(x0, dtype=float); h = (2 * math.log(MPL) - 2 * math.log(MU0)) / STEPS
    for _ in range(STEPS):
        k1 = r.beta(x); k2 = r.beta(x + h / 2 * k1); k3 = r.beta(x + h / 2 * k2); k4 = r.beta(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x
RATIO = 0.005

def planck(Mt, Mh=125.20, a3=0.1180):
    x = flow(start(Mt, Mh, a3)[:, None])[:, 0]
    return x  # G1, G2, G3, Y, lam (squared couplings, G1 in SU(5) normalisation)

def F1(x):
    G1, G2, G3, Y, lam = x; gY2 = 0.6 * G1
    return 6 * lam + 0.75 * gY2 + 2.25 * G2 - 6 * Y

def F2(x):
    G1, G2, G3, Y, lam = x; gY2 = 0.6 * G1
    return (9 * Y**2 + Y * (-7 / 12 * gY2 + 2.25 * G2 - 16 * G3) - 87 / 16 * gY2**2 - 63 / 16 * G2**2
            - 15 / 8 * gY2 * G2 + lam * (-18 * Y + 3 * gY2 + 9 * G2) - 12 * lam**2)

def crit(f, lo=150.0, hi=200.0):
    flo = f(planck(lo))
    for _ in range(30):
        mid = (lo + hi) / 2
        if (f(planck(mid)) > 0) == (flo > 0): lo = mid
        else: hi = mid
    return (lo + hi) / 2

print()
mv = crit(F1); mh = crit(lambda x: F1(x) + RATIO * F2(x))
x = planck(mh)
print(f"Veltman only (F1 = 0): M_t = {mv:.2f} GeV")
print(f"bare mass zero (F1 + {RATIO} F2 = 0): M_t = {mh:.2f} GeV; F1 {F1(x):+.4f}, {RATIO}*F2 {RATIO*F2(x):+.4f}")
g0 = abs(mv - 169.25) <= 0.3 and abs(mh - mv) < 1.0
print(f"H-G0: Veltman within 0.3 of 169.25 and the F2 term moves it by {abs(mh-mv):.2f} (< 1) -> {'met' if g0 else 'NOT MET'}")
g1 = abs(mh - 169.8) <= 1.0
print(f"H-G1: critical M_t within 1.0 GeV of 169.8 -> {'met' if g1 else 'NOT MET'}")
T = abs(172.57 - mh) / 0.76
print(f"T against definition A (172.57, total sigma 0.76): {T:.2f} -> {'disfavoured (T > 3)' if T > 3 else 'not excluded (T <= 3)'}")
