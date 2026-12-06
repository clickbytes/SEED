"""Iteration 49: dictionary compression on independent templates."""
from __future__ import annotations

import importlib.util
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

from seed import feynman

# reuse encode() and the relabelling from iteration 48 without running its experiments
src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter48" / "iter48.py").read_text(encoding="utf-8")
head = src.split("real0, real1, entries, t0, t1 =")[0]
ns: dict = {}
exec(compile(head, "iter48-head", "exec"), ns)
encode = ns["encode"]; names = ns["names"]; w = ns["w"]

eqs = feynman.load()
ph = sp.Symbol("S")


def shape(expr):
    return sp.srepr(expr.xreplace({s: ph for s in expr.free_symbols}))


seen, reps = set(), []
for e in eqs:
    k = shape(e["expr"])
    if k not in seen:
        seen.add(k); reps.append(e)
print(f"formulas {len(eqs)}; template classes {len(reps)}")


def nonleaf(e):
    return {s for s in sp.preorder_traversal(e["expr"]) if s.args}


def drop_subsumed(items):
    keep = list(items)
    changed = True
    while changed:
        changed = False
        for e in list(keep):
            others = set().union(*[nonleaf(o) for o in keep if o is not e]) if len(keep) > 1 else set()
            if nonleaf(e) <= others:
                keep.remove(e); changed = True
                break
    return keep


B = drop_subsumed(reps)
print(f"after dropping subsumed formulas: {len(B)}")

nrng = np.random.default_rng(20261249)


def relabel(e):
    ex = e["expr"]
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    pick = nrng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
    return ex.xreplace({s: sp.Symbol(names[i], positive=True) for s, i in zip(syms, pick)})


for label, items in (("all 100", eqs), ("(A) template representatives", reps), ("(B) A without subsumed formulas", B)):
    b0, b1, ent, t0, t1 = encode([e["expr"] for e in items], min_size=4)
    sv = []
    for _ in range(100):
        x0, x1, _, _, _ = encode([relabel(e) for e in items], min_size=4)
        sv.append(x0 - x1)
    sv = np.array(sv); lo, hi = np.percentile(sv, [2.5, 97.5])
    z = (b0 - b1 - sv.mean()) / sv.std() if sv.std() > 0 else float("inf")
    print(f"{label}: {len(items)} formulas, {t0} tokens; {len(ent)} entries, saved {b0 - b1:.0f} bits ({(b0 - b1) / b0:.1%}); null mean {sv.mean():.0f}, 95% [{lo:.0f}, {hi:.0f}]; above 97.5th: {b0 - b1 > hi}; z = {z:+.1f}")
    for s_, c, sz in ent[:4]:
        print(f"     x{c}, size {sz}: {s_}")
