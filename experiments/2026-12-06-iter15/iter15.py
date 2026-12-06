"""Iteration 15: description-length (MDL) ranking of shapes on Balmer, Kepler and Moseley data."""
from __future__ import annotations

import numpy as np

from seed import fit

BITS_PER_TOKEN = 4.0


def mdl(sp, y):
    y = np.asarray(y, dtype=float)
    F = sp.values
    with np.errstate(all="ignore"):
        r = y[None, :] / F
        m = r.mean(axis=1, keepdims=True)
        rms = np.sqrt(np.mean((r / m - 1) ** 2, axis=1))
    rms = np.maximum(rms, 1e-12)
    total = len(y) * np.log2(rms) + BITS_PER_TOKEN * (2 * sp.leaf_count - 1)
    total[(m[:, 0] <= 0) | ~np.isfinite(total)] = np.inf
    return total, rms


def report(name, grid, y, textbook, max_leaves=5):
    sp = fit.build(grid, leaves=("n", 1, 2, 3, 4), max_leaves=max_leaves)
    total, rms = mdl(sp, y)
    order = np.argsort(total)
    best = int(order[0])
    tb = [i for i in range(sp.size) if fit.same_shape(sp, i, textbook)]
    rank = int(np.where(order == tb[0])[0][0]) + 1 if tb else None
    print(f"\n{name}: P = {len(y)}, {sp.size:,} shapes")
    for i in order[:4]:
        print(f"  {sp.expr(int(i)):<32} leaves {int(sp.leaf_count[i])}  rms {rms[i]:.2e}  total {total[i]:8.1f} bits")
    if tb:
        i = tb[0]
        print(f"  textbook {sp.expr(i):<24} leaves {int(sp.leaf_count[i])}  rms {rms[i]:.2e}  total {total[i]:8.1f} bits  rank {rank}")
    else:
        print("  textbook shape not in the enumerated space")
    print(f"  MDL winner is the textbook shape: {fit.same_shape(sp, best, textbook)}")


def smoke():
    a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19])
    sp = fit.build(a, leaves=("n", 1, 2, 3, 4), max_leaves=4)
    total, _ = mdl(sp, a ** 1.5)
    print("smoke (exact data a^1.5): winner", sp.expr(int(np.argmin(total))))


if __name__ == "__main__":
    smoke()
    n = np.array([3, 4, 5, 6.0])
    report("Balmer (1/lambda, up to a constant)", n, 1 / np.array([656.4614, 486.2721, 434.1692, 410.2892]), 0.25 - 1 / n**2)
    a = np.array([0.387, 0.723, 1.000, 1.524, 5.203, 9.537, 19.19])
    report("Kepler (T against a)", a, np.array([0.241, 0.615, 1.000, 1.881, 11.86, 29.46, 84.01]), a ** 1.5)
    Z = np.arange(12, 31)
    E = np.array([1.254, 1.487, 1.740, 2.014, 2.308, 2.622, 2.957, 3.314, 3.692, 4.091, 4.511, 4.952, 5.415, 5.899, 6.404, 6.930, 7.478, 8.048, 8.639])
    report("Moseley (K-alpha, values recalled, unsourced)", Z, E, (Z - 1.0) ** 2)
