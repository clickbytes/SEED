from __future__ import annotations
import time
import numpy as np, sympy as sp
from seed import feynman
from seed.corpus import load
from seed.symbols import REGISTRY

CONSTS = {"c", "h", "hbar", "kb", "epsilon", "G"}
def dkey(n, corp, i):
    try:
        if corp == "F":
            from seed.feynman import ASSIGN, dim, BASES
            v = dim(ASSIGN[i][n]); return tuple((b, str(x)) for b, x in zip(BASES, v) if x != 0)
        d = REGISTRY[n].dimension.as_dict(); return tuple(sorted((b, str(x)) for b, x in d.items() if x != 0))
    except Exception:
        return ("?", corp, i, n)

items = []
for e in feynman.load() + feynman.load_bonus():
    items.append(("F", e["id"], e["expr"]))
for e in load():
    if isinstance(e.rhs, sp.Basic) and e.rhs.free_symbols:
        items.append(("O", e.eid, e.rhs))

def pattern(ex, corp, i):
    def rec(t):
        if t.is_Symbol:
            return "S" + str(dkey(t.name, corp, i))
        if not t.args:
            return str(t)
        return type(t).__name__ + "(" + ",".join(sorted(rec(a) for a in t.args)) + ")"
    return rec(ex)

def nodes(ex):
    return sum(1 for _ in sp.preorder_traversal(ex))

def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 15 else None

pool = {}
for corp, i, ex in items:
    if nodes(ex) >= 5:
        pool.setdefault(pattern(ex, corp, i), []).append((corp, i))

def links(pick):
    out = []
    for corp, i, ex in items:
        for z in sorted(ex.free_symbols, key=lambda s: s.name):
            if not pick(z.name, ex):
                continue
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or not r.free_symbols or nodes(r) < 5:
                    continue
                for b in pool.get(pattern(r, corp, i), []):
                    if b != (corp, i):
                        out.append((corp, i, z.name, d, b))
                        break
    return out

t0 = time.time()
real = links(lambda n, ex: n in CONSTS)
cross = [l for l in real if l[0] != l[4][0]]
print(f"limits of constants: {len(real)} links, {len(cross)} cross-corpus ({time.time()-t0:.0f}s)")
for l in real:
    print("  ", l)
rng = np.random.default_rng(20261276)
counts = []
for rep in range(10):
    chosen = {}
    def pick(n, ex, rep=rep):
        key = id(ex)
        if key not in chosen:
            nonc = [s.name for s in sorted(ex.free_symbols, key=lambda s: s.name) if s.name not in CONSTS]
            k = sum(1 for s in ex.free_symbols if s.name in CONSTS)
            chosen[key] = set(rng.choice(nonc, size=min(k, len(nonc)), replace=False)) if nonc else set()
        return n in chosen[key]
    counts.append(len(links(pick)))
print(f"control (random non-constant variables, matched counts): {counts}; mean {np.mean(counts):.1f}; max {max(counts)}")
print(f"gate (real above control max): {len(real) > max(counts)}")
