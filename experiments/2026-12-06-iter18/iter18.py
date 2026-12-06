"""Iteration 18: MDL against max-error ranking for 5-leaf planted laws; false alarms of the MDL p-value."""
from __future__ import annotations

import numpy as np

from seed import fit

rng = np.random.default_rng(20261218)
sp = fit.build([1, 2, 3, 4, 5, 6], leaves=("n", 1, 2, 3, 4), max_leaves=5)
F = sp.values


def pick(leaves):
    c = np.flatnonzero((sp.leaf_count == leaves) & (np.abs(F) > 1e-3).all(axis=1) & (np.abs(F) < 1e6).all(axis=1) & (F > 0).all(axis=1))
    return rng.choice(c, size=12, replace=False)


def scores(y):
    with np.errstate(all="ignore"):
        r = y[None, :] / F
        m = r.mean(axis=1, keepdims=True)
        dev = r / m - 1
        mx = np.abs(dev).max(axis=1)
        rms = np.sqrt((dev ** 2).mean(axis=1))
    bad = m[:, 0] <= 0
    mx[bad] = np.inf
    mdl = len(y) * np.log2(np.maximum(rms, 1e-12)) + 4.0 * (2 * sp.leaf_count - 1)
    mdl[bad | ~np.isfinite(mdl)] = np.inf
    return mx, mdl


print("18E1 - planted 5-leaf shapes")
print(f"{'noise':>7}{'strict: max-err':>17}{'strict: MDL':>13}{'shorter picked (max-err)':>26}{'(MDL)':>8}")
truths = pick(5)
for s in (1e-3, 1e-2, 3e-2):
    ha = hb = sa = sb = n = 0
    for r in truths:
        f = F[int(r)]
        for _ in range(10):
            y = 3.7 * f * (1 + s * rng.standard_normal(len(f)))
            mx, mdl = scores(y)
            a, b = int(np.argmin(mx)), int(np.argmin(mdl))
            ha += fit.same_shape(sp, a, f); hb += fit.same_shape(sp, b, f)
            sa += (not fit.same_shape(sp, a, f)) and sp.leaf_count[a] < 5
            sb += (not fit.same_shape(sp, b, f)) and sp.leaf_count[b] < 5
            n += 1
    print(f"{s:>7.0e}{ha / n:>17.0%}{hb / n:>13.0%}{sa / n:>26.0%}{sb / n:>8.0%}")

print("\n18E2 - false alarms of the MDL p-value on random monotone data (p < 0.01)")
fa = 0
for _ in range(40):
    y = np.sort(np.exp(rng.uniform(0, 3, size=6)))
    fa += fit.search(sp, y, "mdl", n_null=100, null="matched").p_chance < 0.01
print(f"{fa}/40 = {fa / 40:.1%}  (gate <= 5%)")
