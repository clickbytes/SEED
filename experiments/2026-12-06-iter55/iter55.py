"""Iteration 55: shape-level pieces learned on the 100 Feynman formulas, applied to the own corpus."""
from __future__ import annotations

import random
from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

from seed import feynman, split
from seed.corpus import load

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter54" / "iter54.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("eq100 = ")[0], "iter54-head", "exec"), ns)
tree, nodes, walk, learn, apply, shuffle_ops, show, subst, is_leaf = (ns[k] for k in ("tree", "nodes", "walk", "learn", "apply", "shuffle_ops", "show", "subst", "is_leaf"))

eq100 = [tree(e["expr"]) for e in feynman.load()]
ent, _ = learn(eq100)
cp = load(); tr, ho = split.partition(cp)


def trees(corpus):
    return [tree(sp.sympify(e.rhs)) for e in corpus]


rng = random.Random(20261255)
physics = lambda s: any(k in show(s) for k in ("Pow2(Add2(Mul3(Pow2(S, -2), Pow2(S, 2), -1), 1), -1/2)", "exp1(", "Pow2(Add2(Mul3(Pow2(S, -1), S, -1), 1), -1)"))
for label, corpus in (("whole own corpus", cp), ("held-out half", ho)):
    t = trees(corpus)
    total = sum(nodes(x) for x in t)
    real = apply(list(t), ent)
    nulls = np.array([apply(shuffle_ops(t, rng), ent) for _ in range(100)])
    hi = np.percentile(nulls, 97.5)
    print(f"{label}: {len(t)} formulas, {total} nodes; saved {real}; shuffled null mean {nulls.mean():.1f}, 95% [{np.percentile(nulls, 2.5):.0f}, {hi:.0f}]; above 97.5th: {real > hi}")
    uses = []
    for k, (s, c, n, g) in enumerate(ent):
        eqs_with = sum(1 for x in t if any(y == s for y in walk(x)))
        occ = sum(1 for x in t for y in walk(x) if y == s)
        if occ:
            uses.append((eqs_with, occ, n, show(s)))
    for eqs_with, occ, n, sh in sorted(uses, reverse=True):
        print(f"   {occ} occurrences in {eqs_with} formulas, {n} nodes: {sh}")
