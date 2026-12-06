"""Iteration 19: census of the pure numbers in FIXED physical laws."""
from __future__ import annotations

import math
from collections import Counter

import numpy as np
import sympy as sp

from seed import determinacy
from seed.corpus import load

cp = load()
rep = determinacy.report(cp)
fixed = rep.of(determinacy.DeterminacyClass.FIXED)
nums = [(d.eid, d.number) for d in fixed if d.number is not None]
print(f"{len(fixed)} FIXED laws, {len(nums)} with an extracted number")


def kind(x):
    x = sp.nsimplify(x)
    if x == 1:
        return "1"
    if x.has(sp.pi):
        return "pi"
    if x.has(sp.sqrt) or any(isinstance(a, sp.Pow) and a.exp.is_Rational and a.exp.q > 1 for a in sp.preorder_traversal(x)):
        return "sqrt"
    if x.is_Rational and x.q <= 4:
        return "rational<=4"
    if x.is_Rational:
        return "rational>4"
    return "other"


cnt = Counter(kind(x) for _, x in nums)
n = len(nums)
for k, v in cnt.most_common():
    print(f"  {k:<12}{v:>4}  {v / n:6.1%}")
vals = Counter(str(sp.nsimplify(x)) for _, x in nums)
print(f"\ndistinct values {len(vals)}; most shared:")
for v, c in vals.most_common(8):
    print(f"  {v:<14}{c:>4} laws")
rng = np.random.default_rng(20261219)
pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, sp.pi]
null = Counter()
M = 1000
for _ in range(M):
    k = int(rng.integers(1, 4))
    x = sp.Integer(1)
    for _ in range(k):
        f = pool[int(rng.integers(len(pool)))]
        x = x * f if rng.random() < 0.5 else x / f
    null[kind(x)] += 1
print("\nnull (products and quotients of 1 to 3 factors from {1..9, pi}):")
for k, v in null.most_common():
    print(f"  {k:<12}{v:>5}  {v / M:6.1%}")
share1 = cnt["1"] / n
sh_irr = (cnt["pi"] + cnt["sqrt"]) / n
print(f"\nprediction (share of 1 above 40%, share with pi or sqrt below 30%): share of 1 = {share1:.0%}, pi or sqrt = {sh_irr:.0%} -> "
      f"{'confirmed' if share1 > 0.4 and sh_irr < 0.3 else 'violated'}")

print("\nby kind of statement (definitions and identities carry the number 1 by construction):")
kinds = {d.eid: d.kind for d in fixed}
for kd in sorted({str(k) for k in kinds.values()}):
    sel = [x for e, x in nums if str(kinds[e]) == kd]
    c = Counter(kind(x) for x in sel)
    print(f"  {kd:<22}{len(sel):>4}  share of 1: {c['1'] / len(sel):5.0%}   pi or sqrt: {(c['pi'] + c['sqrt']) / len(sel):5.0%}")
nd = [x for e, x in nums if str(kinds[e]).split('.')[-1].lower() not in ('definition', 'identity', 'def', 'id')]
c = Counter(kind(x) for x in nd)
print(f"\nwithout definitions and identities: {len(nd)} laws, share of 1 {c['1'] / len(nd):.0%}, rational<=4 {c['rational<=4'] / len(nd):.0%}, pi {c['pi'] / len(nd):.0%}, sqrt {c['sqrt'] / len(nd):.0%}")
