"""Iteration 45: homogeneity of the 100 Feynman equations under the assigned dimensions, with a mutation control."""
from __future__ import annotations

import random
from collections import Counter

from seed import feynman

eqs = feynman.load()
ok = [feynman.check(e)[0] for e in eqs]
print(f"equations {len(eqs)}; homogeneous under the assignments: {sum(ok)}")
print(f"variables per equation: mean {sum(len(e['variables']) for e in eqs) / len(eqs):.2f}; distinct named dimensions used: {len({w for a in feynman.ASSIGN.values() for w in a.values()})}")
print(f"equations with a dimensionless-by-assumption quantity (feynman.FREE): {len(feynman.FREE)}")

# control: change one random variable of each equation to a different named dimension; how many equations still pass?
rnd = random.Random(20261245)
words = sorted(feynman._W)
saved = {k: dict(v) for k, v in feynman.ASSIGN.items()}
passed = Counter()
trials = 20
for _ in range(trials):
    for e in eqs:
        spec = feynman.ASSIGN[e["id"]]
        var = rnd.choice(sorted(spec))
        old = spec[var]
        spec[var] = rnd.choice([w for w in words if w != old])
        passed[feynman.check(e)[0]] += 1
        spec[var] = old
assert feynman.ASSIGN == saved
n = trials * len(eqs)
print(f"control: one variable per equation reassigned at random, {trials} rounds: {passed[True]}/{n} still homogeneous ({passed[True] / n:.1%})")
