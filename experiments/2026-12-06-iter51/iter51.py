"""Iteration 51: dimension-typed dictionary compression of the 100 Feynman formulas."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

from seed import feynman

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter48" / "iter48.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("real0, real1, entries, t0, t1 =")[0], "iter48-head", "exec"), ns)
encode = ns["encode"]

CONSTS = {"G", "c", "h", "kb", "epsilon"}
eqs = feynman.load()
spec = feynman.ASSIGN
use = Counter((n, spec[e["id"]][n]) for e in eqs for n in e["variables"])
pool = sorted(use); w = np.array([use[p] for p in pool], dtype=float)


def typed(expr, assign):
    """assign: variable name -> dimension word. Constants keep their names."""
    syms = sorted(expr.free_symbols, key=lambda s: s.name)
    count = Counter(); sub = {}
    for s in syms:
        if s.name in CONSTS:
            continue
        wd = assign[s.name]
        count[wd] += 1
        sub[s] = sp.Symbol(f"{wd}_{count[wd]}", positive=True)
    return expr.xreplace(sub)


real_typed = [typed(e["expr"], spec[e["id"]]) for e in eqs]
b0, b1, ent, t0, t1 = encode(real_typed, min_size=4)
print(f"typed real: {t0} tokens; {len(ent)} entries; saved {b0 - b1:.0f} bits ({(b0 - b1) / b0:.1%})   [name-based, iteration 48: 826 bits]")
for s_, c, sz in ent[:8]:
    print(f"  x{c}, size {sz}: {s_}")

nrng = np.random.default_rng(20261251)
sv = []
for _ in range(100):
    items = []
    for e in eqs:
        ex = e["expr"]
        syms = [s for s in sorted(ex.free_symbols, key=lambda s: s.name) if s.name not in CONSTS]
        nonconst_pool = [i for i, (n, _) in enumerate(pool) if n not in CONSTS]
        pw = w[nonconst_pool] / w[nonconst_pool].sum()
        picks = nrng.choice(len(nonconst_pool), size=len(syms), replace=False, p=pw)
        mapping = {}
        for s, k in zip(syms, picks):
            n, wd = pool[nonconst_pool[k]]
            mapping[s.name] = wd
        items.append(typed(ex, mapping))
    x0, x1, _, _, _ = encode(items, min_size=4)
    sv.append(x0 - x1)
sv = np.array(sv); lo, hi = np.percentile(sv, [2.5, 97.5])
print(f"typed null: saved mean {sv.mean():.0f}, 95% [{lo:.0f}, {hi:.0f}]")
print(f"gate 1 (above the typed null's 97.5th percentile): {b0 - b1 > hi}")
print(f"gate 2 (typed saving above the name-based 826 bits): {b0 - b1 > 826}")
