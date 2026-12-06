"""Iteration 16: free-shift power law (Z - s)^p on Moseley and Kepler data."""
from __future__ import annotations

import numpy as np

rng = np.random.default_rng(20261216)


def fit(x, y):
    best = (np.inf, None, None, None)
    ly = np.log(y)
    for s in np.arange(0.0, 3.001, 0.01):
        if (x - s <= 0).any():
            continue
        lx = np.log(x - s)
        for p in np.arange(1.0, 3.001, 0.01):
            r = ly - p * lx
            lnA = r.mean()
            rms = np.sqrt(np.mean((r - lnA) ** 2))
            if rms < best[0]:
                best = (rms, s, p, float(np.exp(lnA)))
    return best


def boot(x, y, n=300):
    rms, s, p, A = fit(x, y)
    pred = A * (x - s) ** p
    res = np.log(y / pred)
    ss, ps = [], []
    for _ in range(n):
        yy = pred * np.exp(rng.choice(res, size=len(res), replace=True))
        _, s2, p2, _ = fit(x, yy)
        ss.append(s2); ps.append(p2)
    return (np.percentile(ss, [2.5, 97.5]), np.percentile(ps, [2.5, 97.5]))


Z = np.arange(12, 31, dtype=float)
E = np.array([1.254, 1.487, 1.740, 2.014, 2.308, 2.622, 2.957, 3.314, 3.692, 4.091, 4.511, 4.952, 5.415, 5.899, 6.404, 6.930, 7.478, 8.048, 8.639])
rms, s, p, A = fit(Z, E)
cs, cp = boot(Z, E)
print(f"Moseley (values recalled, unsourced): s = {s:.2f} (95% bootstrap {cs[0]:.2f}..{cs[1]:.2f}), p = {p:.2f} ({cp[0]:.2f}..{cp[1]:.2f}), A = {A:.4g} keV, rms {rms:.2%}")
print(f"  textbook (s = 1, p = 2): A = {np.exp(np.mean(np.log(E) - 2 * np.log(Z - 1))):.4g}, 3/4 Ry = 0.01020 keV")
print(f"  gate: s in [0.5, 1.5] and p in [1.8, 2.2]: {'PASS' if 0.5 <= s <= 1.5 and 1.8 <= p <= 2.2 else 'FAIL'}")

a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19])
T = np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01])
# for Kepler s should be 0; a - s with s > 0 is allowed only up to min(a); the grid above caps s below 3 so use s up to 0.3 here
best = (np.inf,)
for s in np.arange(0.0, 0.381, 0.005):
    lx = np.log(a - s)
    for pp in np.arange(1.0, 2.0001, 0.005):
        r = np.log(T) - pp * lx
        rms2 = np.sqrt(np.mean((r - r.mean()) ** 2))
        if rms2 < best[0]:
            best = (rms2, s, pp)
print(f"Kepler: s = {best[1]:.3f}, p = {best[2]:.3f}, rms {best[0]:.2%}  (gate: s within 0.1 of 0 and p within 0.05 of 1.5: "
      f"{'PASS' if best[1] <= 0.1 and abs(best[2] - 1.5) <= 0.05 else 'FAIL'})")
