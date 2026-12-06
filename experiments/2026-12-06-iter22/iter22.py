"""Iteration 22: leave-one-out on the Moseley free-shift fit, and the Kepler profile."""
from __future__ import annotations

import numpy as np

Z = np.arange(12, 31, dtype=float)
E = np.array([1.254, 1.487, 1.740, 2.014, 2.308, 2.622, 2.957, 3.314, 3.692, 4.091, 4.511, 4.952, 5.415, 5.899, 6.404, 6.930, 7.478, 8.048, 8.639])


def fit(x, y, sgrid, pgrid):
    best = (9, 0, 0)
    ly = np.log(y)
    for s in sgrid:
        lx = np.log(x - s)
        for p in pgrid:
            r = ly - p * lx
            rms = np.sqrt(np.mean((r - r.mean()) ** 2))
            if rms < best[0]:
                best = (rms, s, p)
    return best


sg, pg = np.arange(0, 2.0, 0.01), np.arange(1.9, 2.3, 0.01)
print("22J1 leave-one-out, Moseley")
ps, ss = [], []
for i in range(len(Z)):
    m = np.arange(len(Z)) != i
    rms, s, p = fit(Z[m], E[m], sg, pg)
    ps.append(p); ss.append(s)
    print(f"  without Z = {int(Z[i])}: s = {s:.2f}, p = {p:.2f}, rms {rms:.3%}")
print(f"p range {min(ps):.2f}..{max(ps):.2f}; s range {min(ss):.2f}..{max(ss):.2f}; gate (p within 2.04..2.10): {'stable' if min(ps) >= 2.04 and max(ps) <= 2.10 else 'NOT stable'}")

a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19, 30.07])
T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01, 164.8])
rel = (np.array([0.0005, 0.0005, 0.0005, 0.0005, 0.005, 0.005, 0.005, 0.05]) / T) / np.sqrt(3)   # half unit in the last printed digit
rnd = float(np.sqrt(np.mean(rel ** 2)))
print(f"\n22J2 Kepler profile (8 planets, rounding noise rms {rnd:.3%})")
print(f"{'p':>6}{'best s':>9}{'rms':>9}{'rms / noise':>13}")
best_p = (9, 0)
for p in np.arange(1.40, 1.601, 0.02):
    b = (9, 0)
    for s in np.arange(0, 0.38, 0.005):
        r = np.log(T) - p * np.log(a - s)
        rms = np.sqrt(np.mean((r - r.mean()) ** 2))
        if rms < b[0]:
            b = (rms, s)
    if b[0] < best_p[0]:
        best_p = (b[0], p)
    print(f"{p:>6.2f}{b[1]:>9.3f}{b[0]:>9.3%}{b[0] / rnd:>13.1f}")
print(f"minimum at p = {best_p[1]:.2f}; rms {best_p[0]:.3%} = {best_p[0] / rnd:.1f} x noise; gate: {'PASS' if abs(best_p[1] - 1.5) <= 0.02 and best_p[0] <= 3 * rnd else 'FAIL'}")
