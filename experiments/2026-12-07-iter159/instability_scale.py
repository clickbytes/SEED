"""Iteration 159 (node S9): the Standard Model instability scale at today's inputs.

Plan: docs/iterations/iter-159.md section 4 (committed before this run). Described, not gated.
Run from the repository root: .venv\\Scripts\\python.exe experiments/2026-12-07-iter159/instability_scale.py
Needs src/seed/rgegpu/rgegpu.dll (src/seed/rgegpu/build.bat); without it the numpy path is used (slow: lower N).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from seed import rgegpu as G  # noqa: E402

STEPS = 800
N = 1_000_000 if G.gpu() is not None else 20_000
MH, AS, MW = (125.20, 0.11), (0.1180, 0.0009), (80.3692, 0.0133)
DLAM, DYT = 0.00030, 0.00050
CASES = {"A: 172.57 +- 0.29 (Monte Carlo mass) with 0.3 added for the pole relation": (172.57, float(np.hypot(0.29, 0.3))),
         "B: 172.4 +- 0.7 (pole mass from the cross-section)": (172.4, 0.7)}
SMASH = (3e10, 1.2e11)  # v_sigma window, arXiv 1608.05414 eq. 6
E8_M1 = (1.5e13, 6.5e13)  # lightest heavy neutrino of row E8

print("device:", G.run(G.start(173.0, 125.2, 0.118, 80.37), 173.0, steps=10)["device"])

print("\n== gate: reference point of Buttazzo et al. (M_t 173.34, M_h 125.15, alpha_s 0.1184, M_W 80.384) ==")
ref = G.run(G.start(173.34, 125.15, 0.1184, 80.384), 173.34, steps=STEPS)
lam = ref["x"][0, 4]
ok = abs(lam - (-0.0143)) <= 0.0010
print(f"   lambda(M_Pl) = {lam:+.6f}; required within 0.0010 of -0.0143: {'PASS' if ok else 'FAIL'}")
if not ok:
    sys.exit("gate failed: nothing is read")

print("\n== 1. instability scale against the top mass (M_h 125.20, alpha_s 0.1180, M_W 80.3692) ==")
tops = np.array([170.97, 171.5, 172.0, 172.4, 172.57, 173.2])
X = G.start(tops, MH[0], AS[0], MW[0])
a = G.run(X, tops, steps=STEPS)
b = G.run(X, tops, steps=8 * STEPS)
print("   M_t (GeV) | lambda(M_Pl) | Lambda_I (GeV), 800 steps | 6400 steps | log10")
for i, m in enumerate(tops):
    c, d = a["mu_cross"][i], b["mu_cross"][i]
    txt = "stable to M_Pl" if np.isnan(c) else f"{c:.3e} | {d:.3e} | {np.log10(c):.2f}"
    print(f"   {m:9.2f} | {a['x'][i, 4]:+.5f} | {txt}")

print(f"\n== 2. {N:,} Gaussian draws of all inputs per case (float64, three loops, {STEPS} steps) ==")
rng = np.random.default_rng(159)
for name, (mt, st) in CASES.items():
    Mt = rng.normal(mt, st, N)
    X = G.start(Mt, rng.normal(*MH, N), rng.normal(*AS, N), rng.normal(*MW, N),
                rng.normal(0, DLAM, N), rng.normal(0, DYT, N))
    r = G.run(X, Mt, steps=STEPS)
    c = r["mu_cross"]
    stable = np.isnan(c)
    lg = np.log10(c[~stable])
    # percentiles over all draws: a stable draw counts as above every finite scale
    full = np.where(stable, np.inf, np.log10(np.where(stable, 1.0, c)))
    p16, p50, p84 = np.percentile(full, [16, 50, 84])
    in_smash = np.mean((c >= SMASH[0]) & (c <= SMASH[1]))
    below_e8 = np.mean(c < E8_M1[0])
    print(f"   case {name}")
    print(f"      log10 Lambda_I / GeV: 16% {p16:.2f}, 50% {p50:.2f}, 84% {p84:.2f}; "
          f"finite-only median {np.median(lg):.2f}")
    print(f"      stable up to M_Pl: {stable.mean():.4f}")
    print(f"      inside SMASH's v_sigma window 3e10 to 1.2e11 GeV: {in_smash:.4f}")
    print(f"      below the lightest heavy neutrino of E8 (1.5e13 GeV): {below_e8:.4f}")
