"""Iteration 61: exact parent-child links among the Feynman and bonus formulas, against a relabelling null."""
from __future__ import annotations

import time
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman

eqs = feynman.load() + feynman.load_bonus()
use = Counter(n for e in eqs for n in e["variables"])
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)


def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 20 else None


def links(exprs, ids):
    pool = {}
    for i, ex in zip(ids, exprs):
        pool.setdefault(sp.srepr(ex), []).append(i)
    out = []
    for i, ex in zip(ids, exprs):
        for z in sorted(ex.free_symbols, key=lambda s: s.name):
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or not r.free_symbols:
                    continue
                hit = [a for a in pool.get(sp.srepr(r), []) if a != i]
                if hit:
                    out.append((i, z.name, d, hit[0], str(r)[:60]))
    return out


ids = [e["id"] for e in eqs]
real = links([e["expr"] for e in eqs], ids)
print(f"real: {len(real)} links among {len(eqs)} formulas")
for l in real:
    print("  ", l)

rng = np.random.default_rng(20261261)
null = []
for _ in range(15):
    ex2 = []
    for e in eqs:
        ex = e["expr"]
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        pick = rng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
        ex2.append(ex.xreplace({s: sp.Symbol(names[k], positive=True) for s, k in zip(syms, pick)}))
    null.append(len(links(ex2, ids)))
print(f"null (15 relabellings): {null}; mean {np.mean(null):.1f}; max {max(null)}")
print(f"gate (real above the null maximum): {len(real) > max(null)}")
