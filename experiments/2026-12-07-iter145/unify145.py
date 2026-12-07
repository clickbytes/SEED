"""Iteration 145: do the gauge couplings meet? Plan: docs/iterations/iter-145.md."""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-07-iter134"))
import rge134 as r

MU0, MPL = 173.34, 1.22e19
x0 = r.couplings(math.sqrt(5 / 3) * 0.35830, 0.64779, 1.1666, 0.93690, 0.12604)
mus = np.logspace(3, math.log10(MPL), 400)


def D_curve_sm():
    out, x, mu_prev = [], np.array(x0, float), MU0
    for mu in mus:
        x = r.run(x, mu_prev, mu, 3, steps=60); mu_prev = mu
        a = 4 * math.pi / x[:3]
        out.append((mu, (a.max() - a.min()) / a.mean(), a))
    return out


def D_curve_mssm():
    x = np.array(r.run(x0, MU0, 1e3, 3, steps=400), float)
    a = 4 * math.pi / x[:3]
    b = np.array([33 / 5, 1.0, -3.0])
    out = []
    for mu in mus:
        ai = a - b / (2 * math.pi) * math.log(mu / 1e3)
        out.append((mu, (ai.max() - ai.min()) / ai.mean(), ai))
    return out


for name, f in [("MSSM control (one loop above 1 TeV)", D_curve_mssm), ("Standard Model (3 loops)", D_curve_sm)]:
    c = f(); i = min(range(len(c)), key=lambda k: c[k][1])
    mu, d, a = c[i]
    print(f"{name}: D_min = {d:.4f} at mu = {mu:.2e} GeV; 1/alpha_i there = {[round(float(v), 2) for v in a]}")
    cross = []
    for (p, q) in [(0, 1), (0, 2), (1, 2)]:
        s = [c[k][2][p] - c[k][2][q] for k in range(len(c))]
        ks = [k for k in range(len(c) - 1) if s[k] * s[k + 1] < 0]
        cross.append(f"{p+1}-{q+1}: " + (f"{c[ks[0]][0]:.1e} GeV" if ks else "no crossing below M_Pl"))
    print("  pairwise crossings:", "; ".join(cross))
    if name.startswith("MSSM"):
        mssm_d = d
        ok = d < 0.02 and 1e15 <= mu <= 1e17
        print(f"U2-G0: {'met' if ok else 'NOT MET'}")
    else:
        print(f"U2-G1: D_min {d:.4f} (threshold 0.02), ratio SM/MSSM {d / mssm_d:.1f} -> {'the couplings meet' if d < 0.02 else ('they do not meet' if d / mssm_d > 3 else 'inconclusive')}")
