"""Iteration 53: the 20 bonus equations as held-out data for a dictionary learned on the 100 Feynman equations."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

import numpy as np
import sympy as sp

from seed import feynman

src = (Path(__file__).resolve().parents[1] / "2026-12-06-iter48" / "iter48.py").read_text(encoding="utf-8")
ns: dict = {}
exec(compile(src.split("real0, real1, entries, t0, t1 =")[0], "iter48-head", "exec"), ns)
encode = ns["encode"]; size = ns["size"]

CONSTS = {"G", "c", "h", "kb", "epsilon", "hbar"}
eq100 = feynman.load(); eq20 = feynman.load_bonus()
spec = feynman.ASSIGN
print(f"homogeneous: 100 -> {sum(feynman.check(e)[0] for e in eq100)}, bonus -> {sum(feynman.check(e)[0] for e in eq20)} of 20")


def typed(expr, assign):
    syms = sorted(expr.free_symbols, key=lambda s: s.name)
    count = Counter(); sub = {}
    for s in syms:
        if s.name in CONSTS:
            continue
        count[assign[s.name]] += 1
        sub[s] = sp.Symbol(f"{assign[s.name]}_{count[assign[s.name]]}", positive=True)
    return expr.xreplace(sub)


def apply_entries(exprs, entries):
    """Replace entries (largest first) in the formulas; return nodes saved = sum (size - 1) per occurrence."""
    saved = 0
    for k, (s, _, _) in enumerate(sorted(entries, key=lambda t: -t[2])):
        d = sp.Symbol(f"E{k}")
        for i, ex in enumerate(exprs):
            n = sum(1 for sub in sp.preorder_traversal(ex) if sub == s)
            if n:
                saved += n * (size(s) - 1)
                exprs[i] = ex.xreplace({s: d})
    return saved


nrng = np.random.default_rng(20261253)
use = Counter((n, spec[e["id"]][n]) for e in eq100 for n in e["variables"])
pool = [p for p in sorted(use) if p[0] not in CONSTS]; pw = np.array([use[p] for p in pool], dtype=float); pw /= pw.sum()


def null_typed(e):
    ex = e["expr"]
    syms = [s for s in sorted(ex.free_symbols, key=lambda s: s.name) if s.name not in CONSTS]
    picks = nrng.choice(len(pool), size=len(syms), replace=False, p=pw)
    return typed(ex, {s.name: pool[k][1] for s, k in zip(syms, picks)})


# 53B: dictionary learned on the 100 (typed, entries of at least 4 nodes), applied to the 20
t100 = [typed(e["expr"], spec[e["id"]]) for e in eq100]
_, _, ent, _, _ = encode(t100, min_size=4)
t20 = [typed(e["expr"], spec[e["id"]]) for e in eq20]
tokens20 = sum(size(x) for x in t20)
real_saved = apply_entries(list(t20), ent)
nulls = []
for _ in range(100):
    nulls.append(apply_entries([null_typed(e) for e in eq20], ent))
nulls = np.array(nulls)
print(f"53B: {len(ent)} entries learned on the 100 (typed); applied to the 20 bonus formulas ({tokens20} nodes): nodes saved {real_saved}; null mean {nulls.mean():.1f}, 95% [{np.percentile(nulls, 2.5):.0f}, {np.percentile(nulls, 97.5):.0f}]; above 97.5th: {real_saved > np.percentile(nulls, 97.5)}")

# 53C: fresh dictionary on 120 against its null, increment over the 100
all120 = eq100 + eq20
b0, b1, e120, t0, t1 = encode([typed(e["expr"], spec[e["id"]]) for e in all120], min_size=4)
sv = []
use2 = Counter((n, spec[e["id"]][n]) for e in all120 for n in e["variables"])
pool2 = [p for p in sorted(use2) if p[0] not in CONSTS]; pw2 = np.array([use2[p] for p in pool2], dtype=float); pw2 /= pw2.sum()
for _ in range(100):
    items = []
    for e in all120:
        ex = e["expr"]
        syms = [s for s in sorted(ex.free_symbols, key=lambda s: s.name) if s.name not in CONSTS]
        picks = nrng.choice(len(pool2), size=len(syms), replace=False, p=pw2)
        items.append(typed(ex, {s.name: pool2[k][1] for s, k in zip(syms, picks)}))
    x0, x1, _, _, _ = encode(items, min_size=4)
    sv.append(x0 - x1)
sv = np.array(sv)
c0, c1, _, ct0, _ = encode(t100, min_size=4)
print(f"53C: 120 formulas ({t0} tokens): typed dictionary {len(e120)} entries, saved {b0 - b1:.0f} bits ({(b0 - b1) / b0:.1%}); null mean {sv.mean():.0f} 95% [{np.percentile(sv, 2.5):.0f}, {np.percentile(sv, 97.5):.0f}]; the 100 alone saved {c0 - c1:.0f} bits ({(c0 - c1) / c0:.1%})")
for s_, c, sz in e120[:8]:
    print(f"     x{c}, size {sz}: {s_}")
