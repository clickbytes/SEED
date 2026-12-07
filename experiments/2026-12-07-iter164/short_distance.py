"""Iteration 164 (probe 203): the condition lambda(M_Pl) = 0 stated for the short-distance top mass m_t(m_t).

Plan: docs/iterations/iter-164.md (committed before this run). Gates G0 to G2 and the reading are fixed there.
Run from the repository root: .venv\\Scripts\\python.exe experiments/2026-12-07-iter164/short_distance.py
Uses src/seed/rgegpu (GPU if rgegpu.dll is built, numpy otherwise; the same float64 numbers either way).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from seed import rgegpu as G  # noqa: E402

STEPS = 800
MZ = 91.1876
C = (0.4244, 0.8345, 2.375, 8.49)  # Marquard et al. 2015, eq. 14 (coefficients of alpha_s^(6)(m_t))
Z3 = 1.2020569031595942
NF = 5
B0 = (11 - 2 * NF / 3) / 4
B1 = (102 - 38 * NF / 3) / 16
B2 = (2857 / 2 - 5033 * NF / 18 + 325 * NF ** 2 / 54) / 64
B3 = (149753 / 6 + 3564 * Z3 - (1078361 / 162 + 6508 * Z3 / 27) * NF + (50065 / 162 + 6472 * Z3 / 81) * NF ** 2
      + 1093 * NF ** 3 / 729) / 256
MH, AS, MW = 125.20, 0.1180, 80.3692


def alpha6(mu, as_mz, steps=200):
    """alpha_s at scale mu from alpha_s^(5)(M_Z): four-loop running with n_f = 5, continuous at mu (plan, section 3)."""
    a = np.asarray(as_mz, dtype=float) / math.pi
    mu = np.asarray(mu, dtype=float)
    h = (2 * np.log(mu) - 2 * math.log(MZ)) / steps  # in ln mu^2

    def f(x):
        return -(B0 * x ** 2 + B1 * x ** 3 + B2 * x ** 4 + B3 * x ** 5)

    for _ in range(steps):
        k1 = f(a); k2 = f(a + h / 2 * k1); k3 = f(a + h / 2 * k2); k4 = f(a + h * k3)
        a = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return a * math.pi


def series(a, n):
    return sum(C[k] * a ** (k + 1) for k in range(n))


def to_msbar(M, as_mz, n, a_fixed=None):
    """Solve M = m (1 + sum_{k<=n} c_k a(m)^k) for m = m_t(m_t)."""
    M = np.asarray(M, dtype=float)
    m = M / 1.06
    for _ in range(40):
        a = a_fixed if a_fixed is not None else alpha6(m, as_mz)
        m = M / (1 + series(a, n))
    return m


def yt_eq57(M, a3):
    return 0.93690 + 0.00556 * (M - 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007


def dyt4(M, a3):
    """The four-loop QCD term in the y_t matching at fixed pole mass: -y_t c4 a^4 / (1 + c1 a + c2 a^2 + c3 a^3)."""
    m = to_msbar(M, a3, 3)
    a = alpha6(m, a3)
    return -yt_eq57(M, a3) * C[3] * a ** 4 / (1 + series(a, 3))


def lam_pl(M, Mh, a3, MW, dlam=0.0, dyt=0.0):
    X = G.start(M, Mh, a3, MW, dlam, dyt)
    return G.run(X, M, steps=STEPS)["x"][:, 4]


def m_crit_pole(Mh, a3, MW, dlam=0.0, dyt=0.0, four=False, lo=165.0, hi=180.0, it=40):
    """Pole mass at which lambda(M_Pl) = 0 (bisection; a larger M_t lowers lambda(M_Pl)). Vectorised over the inputs."""
    Mh, a3, MW, dlam, dyt = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, dtype=float)) for v in (Mh, a3, MW, dlam, dyt)))
    lo = np.full(Mh.shape, lo); hi = np.full(Mh.shape, hi)
    for _ in range(it):
        mid = (lo + hi) / 2
        extra = dyt4(mid, a3) if four else 0.0
        pos = lam_pl(mid, Mh, a3, MW, dlam, dyt + extra) > 0
        lo = np.where(pos, mid, lo); hi = np.where(pos, hi, mid)
    return (lo + hi) / 2


print("device:", G.run(G.start(173.0, 125.2, 0.118, 80.37), 173.0, steps=10)["device"])
print(f"four-loop beta coefficients (a = alpha_s/pi, n_f = 5): {B0:.4f} {B1:.4f} {B2:.4f} {B3:.4f}")

# ---------------- G0
print("\n== G0 (engine) ==")
lref = lam_pl(173.34, 125.15, 0.1184, 80.384)[0]
M3 = m_crit_pole(MH, AS, MW)[0]
g0 = abs(lref + 0.0143) <= 0.0010 and abs(M3 - 170.97) <= 0.02
print(f"   lambda(M_Pl) at the reference point {lref:+.5f} (paper -0.0143, tolerance 0.0010)")
print(f"   M_crit(3) at M_h {MH}, alpha_s {AS}, M_W {MW}: {M3:.3f} GeV (iteration 146: 170.97, tolerance 0.02)")
print(f"   G0: {'PASS' if g0 else 'FAIL'}")

# ---------------- G1
print("\n== G1 (conversion) ==")
m_fixed = float(to_msbar(173.513, 0.1185, 4, a_fixed=0.1088))
a_g1 = float(alpha6(163.643, 0.1185))
g1 = abs(m_fixed - 163.643) <= 0.003 and abs(a_g1 - 0.1088) <= 0.0003
print(f"   M 173.513, a fixed 0.1088, four loops -> m = {m_fixed:.4f} GeV (163.643 +- 0.003)")
print(f"   alpha_s^(6)(163.643) from alpha_s(M_Z) 0.1185 = {a_g1:.5f} (0.1088 +- 0.0003)")
print(f"   G1: {'PASS' if g1 else 'FAIL'}")
if not (g0 and g1):
    sys.exit("a gate failed: nothing is read")

# ---------------- G2 and the two chains
print("\n== G2 (four-loop shift of the critical pole mass) ==")
M4 = m_crit_pole(MH, AS, MW, four=True)[0]
shift = M4 - M3
g2 = abs(shift - 0.20) <= 0.05
print(f"   dy_t(4) at M_crit: {float(dyt4(M3, AS)):+.5f}")
print(f"   M_crit(4) = {M4:.3f} GeV; shift {shift:+.3f} GeV (Bednyakov et al. +0.20 +- 0.05): {'PASS' if g2 else 'FAIL'}")
m3 = float(to_msbar(M3, AS, 3))
m4 = float(to_msbar(M4, AS, 4))
print(f"   m_crit(3) = {m3:.3f} GeV (three-loop chain); m_crit(4) = {m4:.3f} GeV (four-loop chain)")
if g2:
    m_c, s = m4, abs(m4 - m3)
    four = True
else:
    m_c, s = m3, 0.20
    four = False
    print("   G2 failed: the four-loop chain is not read; three-loop chain with s = 0.20 GeV")

dm = 0.01
dmdM = float((to_msbar(M4 + dm, AS, 4) - to_msbar(M4 - dm, AS, 4)) / (2 * dm))
print(f"   dm/dM at M_crit: {dmdM:.4f}")

# ---------------- budget by half-shifts through the full chain (all variations in one GPU batch)
print("\n== error budget (half-shifts through the full chain) ==")
var = {"lambda +-0.0003": dict(dlam=0.0003), "y_t +-0.0005": dict(dyt=0.0005), "alpha_s +-0.0009": dict(a3=0.0009),
       "M_h +-0.11": dict(Mh=0.11), "M_W +-0.0133": dict(MW=0.0133)}
rows = []
for name, d in var.items():
    for sgn in (+1, -1):
        p = dict(Mh=MH, a3=AS, MW=MW, dlam=0.0, dyt=0.0)
        for k, v in d.items():
            p[k] += sgn * v
        rows.append(p)
arr = {k: np.array([r[k] for r in rows]) for k in rows[0]}
Mv = m_crit_pole(arr["Mh"], arr["a3"], arr["MW"], arr["dlam"], arr["dyt"], four=four)
mv = to_msbar(Mv, arr["a3"], 4 if four else 3)
half_m, half_M = {}, {}
for i, name in enumerate(var):
    half_m[name] = abs(mv[2 * i] - mv[2 * i + 1]) / 2
    half_M[name] = abs(Mv[2 * i] - Mv[2 * i + 1]) / 2
    print(f"   {name:18s} pole {half_M[name]:.3f} GeV | m_t(m_t) {half_m[name]:.3f} GeV")
x_m = math.hypot(half_m["lambda +-0.0003"], half_m["y_t +-0.0005"])
x_in = math.sqrt(half_m["alpha_s +-0.0009"] ** 2 + half_m["M_h +-0.11"] ** 2 + half_m["M_W +-0.0133"] ** 2)
sig = math.sqrt(x_m ** 2 + x_in ** 2 + s ** 2)
xm_P = math.hypot(half_M["lambda +-0.0003"], half_M["y_t +-0.0005"])
xin_P = math.sqrt(half_M["alpha_s +-0.0009"] ** 2 + half_M["M_h +-0.11"] ** 2 + half_M["M_W +-0.0133"] ** 2)
sig_P = math.sqrt(xm_P ** 2 + xin_P ** 2 + 0.11 ** 2)
print(f"   x_m = {x_m:.3f}, x_in = {x_in:.3f}, s = {s:.3f} -> sigma_pred = {sig:.3f} GeV")

print("\n== statistic ==")
print(f"   m_t(m_t) at lambda(M_Pl) = 0: {m_c:.2f} +- {sig:.2f} GeV")
print(f"   described: pole mass at a threshold scan, renormalon term only: {M4 if four else M3:.2f} +- {sig_P:.2f} GeV")
width_E1 = 0.48 * dmdM
print(f"   E1's width in MS-bar units: 0.48 x {dmdM:.4f} = {width_E1:.3f} GeV")


def bits(sp, R=150.0, sm=0.1):
    return math.log2(R / (math.sqrt(2 * math.pi) * math.hypot(sp, sm)))


bE1 = bits(0.48)
bE14 = bits(sig, R=150.0 * dmdM)
rest = 3.11 + 2.99
print("\n== bits (iteration 155 rule; described) ==")
print(f"   E1: {bE1:.2f} bits; best case with 14 rows {bE1 + rest - math.log2(14):.2f}")
print(f"   E14: R_m = {150 * dmdM:.1f} GeV, {bE14:.2f} bits; best case with 14 rows {bE14 + rest - math.log2(14):.2f}")
# added after the plan, arithmetic on the budget: alpha_s known to +-0.0001 (a future collider), linear scaling
a_fut = half_m["alpha_s +-0.0009"] / 9
sig_fut = math.sqrt(x_m ** 2 + a_fut ** 2 + half_m["M_h +-0.11"] ** 2 + half_m["M_W +-0.0133"] ** 2 + s ** 2)
bfut = bits(sig_fut, R=150.0 * dmdM)
print(f"   (not in the plan) alpha_s +-0.0001: sigma_pred {sig_fut:.3f} GeV, {bfut:.2f} bits, best case {bfut + rest - math.log2(14):.2f}")

print("\n== reading (fixed in the plan) ==")
seal = sig < width_E1
print(f"   sigma_pred {sig:.3f} {'<' if seal else '>='} {width_E1:.3f}: "
      + (f"seal E14: m_t(m_t) = {m_c:.2f} +- {sig:.2f} GeV" if seal else "no seal; negative"))
print(f"   outcome line under E1: the four-loop QCD term moves the pole-scheme value by {shift:+.2f} GeV")
