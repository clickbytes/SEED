"""Iteration 56: bits explained by units, per formula (Monte Carlo over variable redraws)."""
from __future__ import annotations

import math
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman

eqs = feynman.load() + feynman.load_bonus()
spec = feynman.ASSIGN
use = Counter((n, spec[e["id"]][n]) for e in eqs for n in e["variables"])
pool = sorted(use); w = np.array([use[p] for p in pool], dtype=float); w /= w.sum()
dimvec = {k: feynman.dim(k) for k in feynman._W}
rng = np.random.default_rng(20261256)
N = 4000
rows = []
for e in eqs:
    ex = e["expr"]
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    hits = 0
    for _ in range(N):
        picks = rng.choice(len(pool), size=len(syms), replace=False, p=w)
        table = {s.name: dimvec[pool[k][1]] for s, k in zip(syms, picks)}
        try:
            feynman.dim_of(ex, table)
            hits += 1
        except feynman.DimError:
            pass
    leaves = sum(1 for s in sp.preorder_traversal(ex) if isinstance(s, sp.Symbol))
    bits = math.log2(N / hits) if hits else None
    rows.append((e["id"], len(syms), leaves, hits, bits))
known = [b for *_, b in rows if b is not None]
zero = sum(1 for *_, b in rows if b is None)
lowbound = [b if b is not None else math.log2(N) for *_, b in rows]
print(f"{len(rows)} formulas; no hit in {N} draws: {zero} ({zero / len(rows):.0%}); p <= 0.25 (>= 2 bits): {sum(1 for b in lowbound if b >= 2) / len(rows):.0%}")
print(f"bits explained by units per formula (lower bound 12 for zero hits): median {np.median(lowbound):.1f}, quartiles {np.percentile(lowbound, 25):.1f} / {np.percentile(lowbound, 75):.1f}, total >= {sum(lowbound):.0f}")
raw = sum(math.log2(len(pool)) * r[1] for r in rows)
print(f"raw cost of choosing the distinct variables: {raw:.0f} bits (pool {len(pool)} pairs); units explain at least {sum(lowbound) / raw:.1%} of it")
print("prediction (at least 90% of formulas explain >= 2 bits):", sum(1 for b in lowbound if b >= 2) / len(rows) >= 0.9)
by = Counter()
for _id, nv, lv, h, b in rows:
    by[nv] += 0
print("per number of distinct variables (median bits, lower bound):")
for nv in sorted({r[1] for r in rows}):
    vals = [(r[4] if r[4] is not None else math.log2(N)) for r in rows if r[1] == nv]
    print(f"  {nv}: {len(vals)} formulas, median {np.median(vals):.1f}")
