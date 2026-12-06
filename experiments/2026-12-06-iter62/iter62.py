"""Iteration 62: regime parameters of the Feynman and bonus formulas and the constants in them."""
from __future__ import annotations

import itertools
from collections import Counter

import numpy as np
import sympy as sp

from seed import feynman

CONSTS = {"c", "h", "hbar", "kb", "epsilon", "G"}
eqs = feynman.load() + feynman.load_bonus()
spec = feynman.ASSIGN
FUN = (sp.exp, sp.sin, sp.cos, sp.tan, sp.tanh, sp.asin, sp.acos, sp.log)


def table(e):
    return {n: feynman.dim(w) for n, w in spec[e["id"]].items()}


def dimless(ex, tab):
    try:
        return feynman.dim_of(ex, tab) == tuple(sp.Integer(0) * 0 for _ in feynman.BASES) or all(x == 0 for x in feynman.dim_of(ex, tab))
    except Exception:
        return False


def params(e):
    tab = table(e); out = []
    for s in sp.preorder_traversal(e["expr"]):
        cand = None
        if isinstance(s, FUN):
            cand = s.args[0]
        elif isinstance(s, sp.Add):
            nums = [a for a in s.args if a.is_number]
            rest = [a for a in s.args if not a.is_number]
            if nums and rest:
                cand = sp.Add(*rest)
        if cand is not None and cand.free_symbols and dimless(cand, tab):
            out.append(cand)
    # keep maximal ones only
    keep = [c for c in out if not any(c != d and d.has(c) for d in out)]
    uniq = []
    for c in keep:
        if c not in uniq:
            uniq.append(c)
    return uniq


def has_const(ex):
    return any(s.name in CONSTS for s in ex.free_symbols)


def pool(e, rng):
    names = sorted(n for n in e["variables"])
    tab = table(e)
    cands = []
    exps = (-2, -1, 1, 2)
    for k in range(1, min(4, len(names)) + 1):
        for sub in itertools.combinations(names, k):
            for ex in itertools.product(exps, repeat=k):
                vec = [sum(ex[i] * tab[sub[i]][b] for i in range(k)) for b in range(len(feynman.BASES))]
                if all(v == 0 for v in vec):
                    cands.append((sub, ex))
    return cands


rows = []
for e in eqs:
    ps = params(e)
    pl = pool(e, None)
    rows.append((e["id"], ps, pl))

real = [(i, p) for i, ps, pl in rows for p in ps]
nform = sum(1 for _, ps, _ in rows if ps)
print(f"formulas with at least one regime parameter: {nform} of {len(rows)}; parameters: {len(real)}")
rc = sum(has_const(p) for _, p in real)
print(f"real parameters containing a constant: {rc} of {len(real)} ({rc / len(real):.0%})")
kinds = Counter()
for _, p in real:
    cs = sorted(s.name for s in p.free_symbols if s.name in CONSTS)
    kinds["c" if cs == ["c"] else "contains c" if "c" in cs else "kb" if "kb" in cs else "h" if "h" in cs or "hbar" in cs else "other constant" if cs else "no constant"] += 1
print("by type:", dict(kinds))
rng = np.random.default_rng(20261262)
frac = []
for i, ps, pl in rows:
    for p in ps:
        if pl:
            frac.append(np.mean([any(n in CONSTS for n in sub) for sub, ex in pl]))
        else:
            frac.append(0.0)
frac = np.array(frac)
sims = rng.random((5000, len(frac))) < frac
counts = sims.sum(axis=1)
print(f"null (random candidate from the same formula's pool, mean share {frac.mean():.0%}): count mean {counts.mean():.1f}, 95% [{np.percentile(counts, 2.5):.0f}, {np.percentile(counts, 97.5):.0f}]; real {rc}; above 97.5th: {rc > np.percentile(counts, 97.5)}")
print("examples:", [str(p) for _, p in real[:12]])

print("\nreading (b), added after (a) (post hoc): only parameters built from at least two distinct symbols (ratios), not single dimensionless variables such as an angle")
real_b = [(i, p) for i, p in real if len(p.free_symbols) >= 2]
fb = np.array([f for (i, p), f in zip(real, frac) if len(p.free_symbols) >= 2])
rcb = sum(has_const(p) for _, p in real_b)
simsb = rng.random((5000, len(fb))) < fb
cb = simsb.sum(axis=1)
print(f"{len(real_b)} ratio parameters; with a constant {rcb} ({rcb / len(real_b):.0%}); null mean share {fb.mean():.0%}, count mean {cb.mean():.1f}, 95% [{np.percentile(cb, 2.5):.0f}, {np.percentile(cb, 97.5):.0f}]; above 97.5th: {rcb > np.percentile(cb, 97.5)}")
