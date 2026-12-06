"""Iteration 64: leave-one-family-out robustness of the shared-piece dictionary."""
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

eqs = feynman.load()
b0, b1, entries, _, _ = encode([e["expr"] for e in eqs], min_size=4)
print(f"step 0: 100 formulas, {len(entries)} entries, saved {b0 - b1:.0f} bits")
entry_exprs = [s for s, _, _ in entries]


def contains(e, s):
    return any(sub == s for sub in sp.preorder_traversal(e["expr"]))


nrng = np.random.default_rng(20261264)
use = Counter(n for e in eqs for n in e["variables"])
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)


def relabel(ex):
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    pick = nrng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
    return ex.xreplace({s: sp.Symbol(names[i], positive=True) for s, i in zip(syms, pick)})


def step(items, label):
    r0, r1, ent, t0, t1 = encode([e["expr"] for e in items], min_size=4)
    sv = []
    for _ in range(60):
        x0, x1, _, _, _ = encode([relabel(e["expr"]) for e in items], min_size=4)
        sv.append(x0 - x1)
    sv = np.array(sv)
    hi = np.percentile(sv, 97.5)
    print(f"{label}: {len(items)} formulas; {len(ent)} entries; saved {r0 - r1:.0f} bits; null mean {sv.mean():.0f}, 97.5th {hi:.0f}; above: {r0 - r1 > hi}")
    return r0 - r1, hi


left = list(eqs)
step(left, "step 0 (all)")
for k in range(3):
    s = entry_exprs[k]
    removed = [e for e in left if contains(e, s)]
    left = [e for e in left if not contains(e, s)]
    step(left, f"step {k + 1}: removed {len(removed)} formulas containing entry {k + 1} ({str(s)[:40]})")
for k in range(3, 6):
    s = entry_exprs[k]
    left = [e for e in left if not contains(e, s)]
    step(left, f"step {k + 1}: also entry {k + 1} ({str(s)[:40]})")
