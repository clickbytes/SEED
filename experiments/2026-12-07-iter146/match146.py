"""Iteration 146: critical top mass with the matching fits of Buttazzo et al. (arXiv 1307.3536 eq. 55-60).
Plan: docs/iterations/iter-146.md. Uses rge134.py unchanged."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r  # noqa: E402

MPL, STEPS = 1.22e19, 800


def start(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0):
    dt, dh, d3, dw = Mt - 173.34, Mh - 125.15, (a3 - 0.1184) / 0.0007, (MW - 80.384) / 0.014
    lam = 0.12604 + 0.00206 * dh - 0.00004 * dt + dlam
    yt = 0.93690 + 0.00556 * dt - 0.00042 * d3 + dyt
    g2 = 0.64779 + 0.00004 * dt + 0.00011 * dw
    gY = 0.35830 + 0.00011 * dt - 0.00020 * dw
    g3 = 1.1666 + 0.00314 * d3 - 0.00046 * dt
    return np.array(r.couplings(math.sqrt(5 / 3) * gY, g2, g3, yt, lam), dtype=float)


def lam_planck(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0):
    x = np.array(start(Mt, Mh, a3, MW, dlam, dyt))
    h = (2 * math.log(MPL) - 2 * math.log(Mt)) / STEPS  # running starts at mu = M_t
    for _ in range(STEPS):
        k1 = r.beta(x); k2 = r.beta(x + h / 2 * k1); k3 = r.beta(x + h / 2 * k2); k4 = r.beta(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x[4]


def mt_crit(Mh, a3, MW, dlam=0.0, dyt=0.0, lo=165.0, hi=180.0):
    for _ in range(32):
        mid = (lo + hi) / 2
        if lam_planck(mid, Mh, a3, MW, dlam, dyt) > 0:
            lo = mid  # a larger M_t lowers lambda(M_Pl)
        else:
            hi = mid
    return (lo + hi) / 2


# M-G0
lref = lam_planck(173.34, 125.15, 0.1184, 80.384)
eq61 = 173.34 - 0.0143 / 0.0066
cref = mt_crit(125.15, 0.1184, 80.384)
g0 = abs(lref + 0.0143) <= 0.0010 and abs(cref - eq61) <= 0.3
print(f"M-G0: lambda(M_Pl) at the reference point {lref:+.5f} (paper -0.0143); critical M_t at the reference {cref:.2f} GeV vs eq. 61 {eq61:.2f} -> {'met' if g0 else 'NOT MET'}")

# statistic
Mh, a3, MW = 125.20, 0.1180, 80.3692
mc = mt_crit(Mh, a3, MW)


def half_shift(**kw):
    up = {k: v[0] for k, v in kw.items()}
    dn = {k: v[1] for k, v in kw.items()}
    base = dict(Mh=Mh, a3=a3, MW=MW, dlam=0.0, dyt=0.0)
    return abs(mt_crit(**{**base, **up}) - mt_crit(**{**base, **dn})) / 2


s_lam = half_shift(dlam=(0.00030, -0.00030))
s_yt = half_shift(dyt=(0.00050, -0.00050))
s_as = half_shift(a3=(a3 + 0.0009, a3 - 0.0009))
s_mh = half_shift(Mh=(Mh + 0.11, Mh - 0.11))
s_mw = half_shift(MW=(MW + 0.0133, MW - 0.0133))
x_m = math.hypot(s_lam, s_yt)
x_in = math.sqrt(s_as ** 2 + s_mh ** 2 + s_mw ** 2)
tot = math.sqrt(x_m ** 2 + x_in ** 2 + 0.3 ** 2)
print(f"critical M_t at M_h {Mh}, alpha_s {a3}, M_W {MW}: {mc:.2f} GeV")
print(f"  matching: lambda(M_t) +-0.0003 -> {s_lam:.3f} GeV; y_t(M_t) +-0.0005 -> {s_yt:.3f} GeV; x_m = {x_m:.3f}")
print(f"  inputs: alpha_s +-0.0009 -> {s_as:.3f}; M_h +-0.11 -> {s_mh:.3f}; M_W +-0.0133 -> {s_mw:.3f}; x_in = {x_in:.3f}")
print(f"PREDICTION for the watch list: M_t(pole) = {mc:.2f} +- {tot:.2f} GeV (incl. 0.3 non-perturbative)")
print(f"eq. 61 at the same inputs (M_W not in it): {173.34 + (-0.0143 + 0.0018 * (a3 - 0.1184) / 0.0007 + 0.0029 * (Mh - 125.15)) / 0.0066:.2f} GeV")

# M-G1 and the reading of iteration 140
moved = abs(mc - 170.81) > 0.3
print(f"M-G1: shift from 170.81 is {mc - 170.81:+.2f} GeV -> {'more than 0.3: earlier T values recomputed' if moved else 'within 0.3: earlier numbers stand'}")
defs = [("A PDG direct (MC) average", 172.57, 0.29, 0.5), ("B ATLAS+CMS combination (MC)", 172.52, 0.33, 0.5), ("C PDG cross-section (pole)", 172.4, 0.7, 0.0)]
Ts = []
for name, m, se, ss in defs:
    sig = math.sqrt(se ** 2 + ss ** 2 + x_m ** 2 + x_in ** 2 + 0.3 ** 2)
    T = abs(m - mc) / sig
    Ts.append(T)
    print(f"  {name}: {m} +- {se}, scheme {ss}; sigma {sig:.2f}; T = {T:.2f}")
tmin = min(Ts)
print(f"reading (registered in iteration 140): min T = {tmin:.2f} -> "
      + ("lead 43 alive (T < 2 for at least one definition)" if tmin < 2 else ("rejected at M_Pl (T > 5 for all)" if tmin > 5 else "strained (2 <= T <= 5 for all)")))
