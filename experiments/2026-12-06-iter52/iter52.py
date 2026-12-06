"""Iteration 52: dictionary compression on the repository's own 166 equations (second, non-independent corpus)."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

from seed import split
from seed.corpus import load

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter48" / "iter48.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("real0, real1, entries, t0, t1 =")[0], "iter48-head", "exec"), ns)
encode = ns["encode"]

cp = load()
tr, ho = split.partition(cp)
consts = {s.name for s in cp.registry if s.value is not None}
use = Counter(n for e in cp for n in e.free_names if n not in consts)
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)
nrng = np.random.default_rng(20261252)


def rhs(e):
    return sp.sympify(e.rhs)


def relabel(ex):
    syms = [s for s in sorted(ex.free_symbols, key=lambda s: s.name) if s.name not in consts]
    pick = nrng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
    return ex.xreplace({s: sp.Symbol(names[i], positive=True) for s, i in zip(syms, pick)})


def run(label, corpus):
    items = [rhs(e) for e in corpus]
    b0, b1, ent, t0, t1 = encode(items, min_size=4)
    sv = []
    for _ in range(100):
        x0, x1, _, _, _ = encode([relabel(x) for x in items], min_size=4)
        sv.append(x0 - x1)
    sv = np.array(sv); lo, hi = np.percentile(sv, [2.5, 97.5])
    print(f"{label}: {len(items)} formulas, {t0} tokens; {len(ent)} entries; saved {b0 - b1:.0f} bits ({(b0 - b1) / b0:.1%}); null mean {sv.mean():.0f}, 95% [{lo:.0f}, {hi:.0f}]; above 97.5th: {b0 - b1 > hi}")
    for s_, c, sz in ent[:6]:
        print(f"     x{c}, size {sz}: {s_}")


run("whole corpus", cp)
run("held-out half", ho)
run("train half", tr)

# cross-corpus transfer: Feynman-set pieces (up to renaming of the quantity) searched in the own corpus
X, W, T = sp.Wild("X"), sp.Wild("W"), sp.Wild("T")
cs = {s.name: s for s in cp.registry.dimensionless()} if False else {}
c = sp.Symbol("c", positive=True); kb = sp.Symbol("k_B", positive=True); hbar = sp.Symbol("hbar", positive=True)
pieces = {
    "Lorentz factor 1/sqrt(1 - X^2/c^2)": 1 / sp.sqrt(1 - X**2 / c**2),
    "1 - X^2/c^2": 1 - X**2 / c**2,
    "Doppler 1/(1 - X/c)": 1 / (1 - X / c),
    "Bose factor 1/(exp(hbar W/(k_B T)) - 1)": 1 / (sp.exp(hbar * W / (kb * T)) - 1),
}
items = [(e.eid, rhs(e)) for e in cp]
print("\ncross-corpus transfer (counts of own-corpus right-hand sides containing the piece):")
for label, pat in pieces.items():
    hits = [eid for eid, ex in items if any(sub.match(pat) is not None for sub in sp.preorder_traversal(ex) if sub.args)]
    print(f"  {label}: {len(hits)} formulas {hits[:8]}")
