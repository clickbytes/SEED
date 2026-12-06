"""Iteration 20: how many of the pi's in FIXED laws sit next to epsilon_0 / mu_0 (SI convention)?"""
from __future__ import annotations

import sympy as sp

from seed import determinacy
from seed.corpus import load

cp = load()
fixed = determinacy.report(cp).of(determinacy.DeterminacyClass.FIXED)
rows = []
for d in fixed:
    eq = cp[d.eid]
    names = {s.name for s in (sp.sympify(eq.lhs).free_symbols | sp.sympify(eq.rhs).free_symbols)}
    rows.append((d.eid, bool(names & {"epsilon_0", "mu_0"}), d.number is not None and sp.nsimplify(d.number).has(sp.pi)))
conv = [r for r in rows if r[1]]
rest = [r for r in rows if not r[1]]
pc = sum(r[2] for r in conv) / len(conv)
pr = sum(r[2] for r in rest) / len(rest)
print(f"laws with epsilon_0 or mu_0: {len(conv)}, containing pi: {sum(r[2] for r in conv)} ({pc:.0%})")
print(f"all other FIXED laws:        {len(rest)}, containing pi: {sum(r[2] for r in rest)} ({pr:.0%})")
print(f"pi-containing laws in total: {sum(r[2] for r in rows)}; of them with epsilon_0/mu_0: {sum(r[1] and r[2] for r in rows)}")
print("the others:", [r[0] for r in rest if r[2]])
print(f"prediction (at least 2x): {'confirmed' if pc >= 2 * pr else 'violated'}")
