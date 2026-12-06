"""Iteration 47: shared sub-structure among the 100 Feynman formulas, with a relabelling null."""
from __future__ import annotations

import random
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman

CONSTS = {"G", "c", "h", "kb", "epsilon"}
eqs = feynman.load()
vocab = sorted({n for e in eqs for n in e["variables"]})


def nodes(expr):
    """Non-leaf subexpressions (with multiplicity) of one tree."""
    return [s for s in sp.preorder_traversal(expr) if s.args]


def only_consts(s):
    return all(sym.name in CONSTS for sym in s.free_symbols)


def ratio(exprs, drop_const):
    allnodes = [s for ex in exprs for s in nodes(ex) if not (drop_const and only_consts(s))]
    return 1 - len(set(allnodes)) / len(allnodes), len(allnodes), len(set(allnodes)), Counter(allnodes)


rng = random.Random(20261247)


def relabel(eq):
    ex = eq["expr"]
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    new = rng.sample(vocab, len(syms))
    return ex.xreplace({s: sp.Symbol(n, positive=True) for s, n in zip(syms, new)})


for drop in (False, True):
    real, n, d, cnt = ratio([e["expr"] for e in eqs], drop)
    null = []
    for _ in range(200):
        null.append(ratio([relabel(e) for e in eqs], drop)[0])
    null = np.array(null)
    lo, hi = np.percentile(null, [2.5, 97.5])
    print(f"({'b: constants-only subtrees excluded' if drop else 'a: all non-leaf subtrees'}) nodes {n}, distinct {d}, compression {real:.3f}; null mean {null.mean():.3f} sd {null.std():.3f}, 95% [{lo:.3f}, {hi:.3f}]; above 97.5th: {real > hi}; z = {(real - null.mean()) / null.std():+.1f}")
    if drop:
        print("top repeated subexpressions in (b):")
        for s, c in cnt.most_common(12):
            if c > 1:
                print(f"  x{c}: {s}")

# second null: relabel with names drawn in proportion to how many equations use them (quantity popularity kept)
use = Counter(n for e in eqs for n in e["variables"])
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)
nrng = np.random.default_rng(20261248)


def relabel_pop(eq):
    ex = eq["expr"]
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    pick = nrng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
    return ex.xreplace({s: sp.Symbol(names[i], positive=True) for s, i in zip(syms, pick)})


print("\npopularity-preserving null (names drawn in proportion to the number of laws using them):")
for drop in (False, True):
    real = ratio([e["expr"] for e in eqs], drop)[0]
    null = np.array([ratio([relabel_pop(e) for e in eqs], drop)[0] for _ in range(200)])
    lo, hi = np.percentile(null, [2.5, 97.5])
    print(f"({'b' if drop else 'a'}) real {real:.3f}; null mean {null.mean():.3f} sd {null.std():.3f}, 95% [{lo:.3f}, {hi:.3f}]; above 97.5th: {real > hi}; z = {(real - null.mean()) / null.std():+.1f}")
