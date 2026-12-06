"""Iteration 17: planted-law recall, maximum error versus description length."""
from __future__ import annotations

import numpy as np

from seed import fit

rng = np.random.default_rng(20261217)
sp = fit.build([1, 2, 3, 4, 5, 6], leaves=("n", 1, 2, 3, 4), max_leaves=5)
cand = np.flatnonzero((sp.leaf_count >= 2) & (sp.leaf_count <= 4) & (np.abs(sp.values) > 1e-3).all(axis=1)
                      & (np.abs(sp.values) < 1e6).all(axis=1) & (sp.values > 0).all(axis=1))
truths = rng.choice(cand, size=12, replace=False)
F = sp.values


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


print(f"{'noise':>7}{'strict: max-err':>17}{'strict: MDL':>13}{'longer shape picked (max-err)':>32}{'(MDL)':>8}")
for s in (1e-3, 1e-2, 3e-2):
    ha = hb = la = lb = n = 0
    for r in truths:
        f = F[int(r)]
        for _ in range(10):
            y = 3.7 * f * (1 + s * rng.standard_normal(len(f)))
            mx, mdl = scores(y)
            a, b = int(np.argmin(mx)), int(np.argmin(mdl))
            ha += fit.same_shape(sp, a, f); hb += fit.same_shape(sp, b, f)
            la += (not fit.same_shape(sp, a, f)) and sp.leaf_count[a] > sp.leaf_count[int(r)]
            lb += (not fit.same_shape(sp, b, f)) and sp.leaf_count[b] > sp.leaf_count[int(r)]
            n += 1
    print(f"{s:>7.0e}{ha / n:>17.0%}{hb / n:>13.0%}{la / n:>32.0%}{lb / n:>8.0%}")
