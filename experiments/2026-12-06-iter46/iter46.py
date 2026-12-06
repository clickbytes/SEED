"""Iteration 46: unit-fixed share of the 100 Feynman equations against a vocabulary null."""
from __future__ import annotations

import random

import numpy as np
import sympy as sp

from seed import feynman

CONSTS = {"G", "c", "h", "kb", "epsilon"}
eqs = feynman.load()
spec = feynman.ASSIGN
pool = sorted({(n, w) for e in eqs for n, w in spec[e["id"]].items()})
vec = {w: np.array([float(x) for x in feynman.dim(w)]) for w in feynman._W}


def k_of(items, remove_consts=False):
    """items: list of (name, word). k = independent dimensionless groups."""
    if remove_consts:
        cs = [vec[w] for n, w in items if n in CONSTS]
        rest = [vec[w] for n, w in items if n not in CONSTS]
        if not rest:
            return 0
        M = np.array(rest + cs).T
        base = np.linalg.matrix_rank(np.array(cs).T) if cs else 0
        return len(rest) - (np.linalg.matrix_rank(M) - base)
    M = np.array([vec[w] for _, w in items]).T
    return len(items) - np.linalg.matrix_rank(M)


def share(ks):
    ks = np.array(ks); pos = ks >= 1
    return float((ks[pos] == 1).mean()), float((ks == 0).mean()), int(pos.sum())


rng = random.Random(20261246)
for label, drop_free, remove in (("(a) as given", False, False), ("(b) constants set to 1", False, True),
                                 ("(c) as given, without FREE equations", True, False), ("(c) constants set to 1, without FREE equations", True, True)):
    sel = [e for e in eqs if not (drop_free and e["id"] in feynman.FREE)]
    real = [k_of([(n, spec[e["id"]][n]) for n in e["variables"] + [e["output"]]], remove) for e in sel]
    rs, r0, rn = share(real)
    # corpus-level null distribution of the share, 400 repetitions of one draw per equation
    dist = []
    for _ in range(400):
        ks = [k_of(rng.sample(pool, len(e["variables"]) + 1), remove) for e in sel]
        dist.append(share(ks)[0])
    dist = np.array(dist)
    lo, hi = np.percentile(dist, [2.5, 97.5])
    ks_null = [k_of(rng.sample(pool, len(e["variables"]) + 1), remove) for e in sel for _ in range(20)]
    ns, n0, _ = share(ks_null)
    print(f"{label}: n={len(sel)} real unit-fixed share {rs:.1%} (k=0 {r0:.1%}); null share {ns:.1%} (k=0 {n0:.1%}); corpus-level null 2.5-97.5% [{lo:.1%}, {hi:.1%}]; real minus null mean {100 * (rs - dist.mean()):+.1f} points; within 5 points: {abs(rs - dist.mean()) <= 0.05}; above 97.5th pct: {rs > hi}")

# stratified by the number of quantities in the law (variables + output), reading (a)
from collections import defaultdict
by = defaultdict(lambda: [0, 0, 0, 0])      # n -> [real fixed, real total, null fixed, null total (with k>=1)]
for e in eqs:
    n = len(e["variables"]) + 1
    k = k_of([(v, spec[e["id"]][v]) for v in e["variables"] + [e["output"]]])
    by[n][0] += k == 1; by[n][1] += 1
    for _ in range(100):
        kn = k_of(rng.sample(pool, n))
        if kn >= 1:
            by[n][3] += 1; by[n][2] += kn == 1
print("\nby number of quantities n: real (fixed/total), null share of k=1 among k>=1")
for n in sorted(by):
    f, t, nf, nt = by[n]
    print(f"  n={n:2d}: real {f}/{t}" + (f" = {f / t:.0%}" if t else "") + f"; null {nf / nt:.0%}" if nt else f"  n={n:2d}: real {f}/{t}")
sizes = [len(e["variables"]) + 1 for e in eqs]
print(f"\nmean quantities per law: Feynman {np.mean(sizes):.2f} (own corpus: 3.75)")
