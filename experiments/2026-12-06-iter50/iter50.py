"""Iteration 50: census of numeric atoms in the 100 Feynman formulas (replication of the F002 census, not unit-fixed only)."""
from __future__ import annotations

from collections import Counter

import sympy as sp

from seed import feynman

atoms = Counter()
per_eq = []
for e in feynman.load():
    nums = [s for s in sp.preorder_traversal(e["expr"]) if s.is_number and not s.args]
    per_eq.append(len(nums))
    for s in nums:
        atoms[str(s)] += 1
total = sum(atoms.values())
print(f"numeric atoms: {total} in 100 formulas ({sum(1 for n in per_eq if n == 0)} formulas have none); distinct {len(atoms)}")
print("most common:", dict(atoms.most_common(14)))
small_int = sum(c for k, c in atoms.items() if k.lstrip("-").isdigit() and abs(int(k)) <= 9)
rat = sum(c for k, c in atoms.items() if "/" in k)
pi = sum(c for k, c in atoms.items() if k == "pi")
other = total - small_int - rat - pi
print(f"integers 1..9: {small_int/total:.1%}; rationals: {rat/total:.1%}; pi: {pi/total:.1%}; other: {other/total:.1%} ({[k for k in atoms if not (k.lstrip('-').isdigit() or '/' in k or k == 'pi')]})")
