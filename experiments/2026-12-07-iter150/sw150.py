"""Iteration 150: the 2009 Higgs-mass prediction of Shaposhnikov and Wetterich, scored at today's inputs.
Plan: docs/iterations/iter-150.md. Instrument: rge134.py (three loops) with the matching of iteration 146."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r  # noqa: E402

STEPS = 800
KTR = 1.0e19


def start(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0):  # Buttazzo et al. eq. 55-60, as in iteration 146
    dt, dh, d3, dw = Mt - 173.34, Mh - 125.15, (a3 - 0.1184) / 0.0007, (MW - 80.384) / 0.014
    lam = 0.12604 + 0.00206 * dh - 0.00004 * dt + dlam
    yt = 0.93690 + 0.00556 * dt - 0.00042 * d3 + dyt
    g2 = 0.64779 + 0.00004 * dt + 0.00011 * dw
    gY = 0.35830 + 0.00011 * dt - 0.00020 * dw
    g3 = 1.1666 + 0.00314 * d3 - 0.00046 * dt
    return np.array(r.couplings(math.sqrt(5 / 3) * gY, g2, g3, yt, lam), dtype=float)


def lam_at(mu1, Mt, Mh, a3, MW, dlam=0.0, dyt=0.0):
    x = start(Mt, Mh, a3, MW, dlam, dyt)
    h = (2 * math.log(mu1) - 2 * math.log(Mt)) / STEPS
    for _ in range(STEPS):
        k1 = r.beta(x); k2 = r.beta(x + h / 2 * k1); k3 = r.beta(x + h / 2 * k2); k4 = r.beta(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x[4]


def mh_star(Mt, a3, MW, mu1=KTR, dlam=0.0, dyt=0.0, lo=110.0, hi=145.0):
    for _ in range(30):
        mid = (lo + hi) / 2
        if lam_at(mu1, Mt, mid, a3, MW, dlam, dyt) < 0:
            lo = mid  # a larger Higgs mass raises lambda at high scale
        else:
            hi = mid
    return (lo + hi) / 2


def eq12(mt, a3):
    return 126.3 + 4.1 * (mt - 171.2) / 2.1 - 1.5 * (a3 - 0.1176) / 0.002


# SW-G0
g = mh_star(171.3, 0.1176, 80.384)
print(f"SW-G0: instrument M_h* at m_t 171.3, alpha_s 0.1176: {g:.2f} GeV; their eq. 12 gives {eq12(171.3, 0.1176):.2f} (+-2.2) -> {'met' if abs(g - 126.5) <= 2.2 else 'NOT MET'}")

# the 2009 prediction as written
p09, s09 = eq12(171.3, 0.1176), 2.2
z09 = abs(125.20 - p09) / math.hypot(s09, 0.11)
print(f"2009 prediction as written: {p09:.2f} +- {s09} GeV; measured 125.20 +- 0.11 -> {z09:.2f} sigma -> {'came true at the stated precision' if z09 < 2 else 'missed'}")

# today
a3, MW = 0.1180, 80.3692
base = {name: mh_star(m, a3, MW) for name, m in [("A", 172.57), ("B", 172.52), ("C", 172.4)]}
dMt = (mh_star(172.57 + 0.5, a3, MW) - mh_star(172.57 - 0.5, a3, MW)) / 1.0
s_as = abs(mh_star(172.57, a3 + 0.0009, MW) - mh_star(172.57, a3 - 0.0009, MW)) / 2
s_lam = abs(mh_star(172.57, a3, MW, dlam=0.0003) - mh_star(172.57, a3, MW, dlam=-0.0003)) / 2
s_yt = abs(mh_star(172.57, a3, MW, dyt=0.0005) - mh_star(172.57, a3, MW, dyt=-0.0005)) / 2
s_mw = abs(mh_star(172.57, a3, MW + 0.0133) - mh_star(172.57, a3, MW - 0.0133)) / 2
print(f"dM_h*/dM_t = {dMt:.3f}; alpha_s -> {s_as:.3f} GeV; matching lambda -> {s_lam:.3f}, y_t -> {s_yt:.3f}; M_W -> {s_mw:.4f}")
Ts = []
for (name, m, se, ss) in [("A PDG direct (MC)", 172.57, 0.29, 0.5), ("B ATLAS+CMS (MC)", 172.52, 0.33, 0.5), ("C cross-section (pole)", 172.4, 0.7, 0.0)]:
    mh = base[name[0]]
    s_mt = abs(dMt) * math.sqrt(se ** 2 + ss ** 2 + 0.3 ** 2)
    sig = math.sqrt(s_mt ** 2 + s_as ** 2 + s_lam ** 2 + s_yt ** 2 + s_mw ** 2)
    T = abs(125.20 - mh) / math.hypot(sig, 0.11)
    Ts.append(T)
    print(f"  {name}: M_t {m}: M_h* = {mh:.2f} +- {sig:.2f} GeV (top mass part {s_mt:.2f}); measured 125.20 -> T = {T:.2f}; eq. 12 at these inputs {eq12(m, a3):.2f}")
tmin = min(Ts)
print("reading (registered in iteration 140): min T = %.2f -> %s" % (tmin, "alive (T < 2 for at least one definition)" if tmin < 2 else ("rejected (T > 5 for all)" if tmin > 5 else "strained (2 <= T <= 5 for all)")))
for mu in (1.22e19, 2.4e18):
    print(f"described: M_h* at M_t 172.57 with the condition at {mu:.2e} GeV: {mh_star(172.57, a3, MW, mu1=mu):.2f} GeV")
