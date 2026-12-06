"""Iteration 48: greedy dictionary compression of the 100 Feynman formulas, in bits, with a relabelling null."""
from __future__ import annotations

import math
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman

eqs = feynman.load()
use = Counter(n for e in eqs for n in e["variables"])
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)


def toks(expr):
    out = []
    for s in sp.preorder_traversal(expr):
        out.append(("sym", s.name) if isinstance(s, sp.Symbol) else ("num", str(s)) if s.is_number and not s.args else ("op", type(s).__name__ + str(len(s.args))))
    return out


def size(s):
    return sum(1 for _ in sp.preorder_traversal(s))


def encode(exprs, max_entries=60, min_size=0):
    exprs = list(exprs)
    base_tokens = sum(len(toks(e)) for e in exprs)
    types0 = len({t for e in exprs for t in toks(e)})
    bits0 = base_tokens * math.log2(types0)
    entries = []
    cur = exprs[:]
    for i in range(max_entries):
        cnt = Counter(s for e in cur for s in sp.preorder_traversal(e) if s.args)
        best = None
        for s, c in cnt.items():
            if c < 2:
                continue
            sz = size(s)
            if sz < min_size:
                continue
            gain = (sz - 1) * (c - 1) - 1
            if best is None or gain > best[0]:
                best = (gain, s, c, sz)
        if best is None or best[0] <= 0:
            break
        _, s, c, sz = best
        d = sp.Symbol(f"D{i}")
        cur = [e.xreplace({s: d}) for e in cur]
        entries.append((s, c, sz))
    body = sum(len(toks(e)) for e in cur)
    defs = sum(len(toks(s)) for s, _, _ in entries)
    types = len({t for e in cur for t in toks(e)} | {t for s, _, _ in entries for t in toks(s)})
    bits1 = (body + defs) * math.log2(types)
    return bits0, bits1, entries, base_tokens, body + defs


real0, real1, entries, t0, t1 = encode([e["expr"] for e in eqs])
print(f"real: {t0} tokens -> {t1} tokens with {len(entries)} dictionary entries; bits {real0:.0f} -> {real1:.0f}; saved {real0 - real1:.0f} bits ({(real0 - real1) / real0:.1%})")
print("first entries (net tokens saved = (size-1)(count-1)-1):")
for s, c, sz in entries[:10]:
    print(f"  x{c}, size {sz}: {s}")

nrng = np.random.default_rng(20261248)


def relabel(e):
    ex = e["expr"]
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    pick = nrng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
    return ex.xreplace({s: sp.Symbol(names[i], positive=True) for s, i in zip(syms, pick)})


saved, frac, nent = [], [], []
for _ in range(100):
    b0, b1, ent, _, _ = encode([relabel(e) for e in eqs])
    saved.append(b0 - b1); frac.append((b0 - b1) / b0); nent.append(len(ent))
saved = np.array(saved)
lo, hi = np.percentile(saved, [2.5, 97.5])
print(f"null (popularity-preserving relabelling, 100 runs): saved mean {saved.mean():.0f} bits, 95% [{lo:.0f}, {hi:.0f}]; fraction {np.mean(frac):.1%}; entries mean {np.mean(nent):.1f}")
print(f"real saved {real0 - real1:.0f} bits; above the 97.5th percentile: {real0 - real1 > hi}; z = {(real0 - real1 - saved.mean()) / saved.std():+.1f}")

print("\nreading (b): dictionary entries must have at least 4 nodes (no bare reciprocals or squares of one symbol)")
r0, r1, ent, t0, t1 = encode([e["expr"] for e in eqs], min_size=4)
print(f"real: {t0} -> {t1} tokens with {len(ent)} entries; saved {r0 - r1:.0f} bits ({(r0 - r1) / r0:.1%})")
for s_, c, sz in ent[:8]:
    print(f"  x{c}, size {sz}: {s_}")
sv = []
for _ in range(100):
    b0, b1, _, _, _ = encode([relabel(e) for e in eqs], min_size=4)
    sv.append(b0 - b1)
sv = np.array(sv); lo, hi = np.percentile(sv, [2.5, 97.5])
print(f"null: saved mean {sv.mean():.0f}, 95% [{lo:.0f}, {hi:.0f}]; real above 97.5th: {r0 - r1 > hi}; z = {(r0 - r1 - sv.mean()) / sv.std():+.1f}")
