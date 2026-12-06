from __future__ import annotations
from collections import Counter
from fractions import Fraction
import math
import numpy as np, sympy as sp
from seed import feynman

eqs = feynman.load() + feynman.load_bonus()
rng = np.random.default_rng(20261268)

def ev(ex, sub):
    try:
        return complex(ex.xreplace(sub).evalf())
    except Exception:
        return None

def degree(ex, x):
    fs = sorted(ex.free_symbols, key=lambda s: s.name)
    ks = []
    for _ in range(3):
        base = {s: float(rng.uniform(0.3, 0.9)) for s in fs}
        f0 = ev(ex, base)
        if f0 is None or abs(f0) < 1e-12:
            return None
        r = []
        for lam in (2.0, 3.0, 5.0):
            s2 = dict(base); s2[x] = base[x] * lam
            f1 = ev(ex, s2)
            if f1 is None:
                return None
            q = f1 / f0
            if abs(q.imag) > 1e-9 or q.real <= 0:
                return None
            r.append(math.log(q.real) / math.log(lam))
        if max(r) - min(r) > 1e-6:
            return None
        ks.append(r[0])
    if max(ks) - min(ks) > 1e-6:
        return None
    if not all(math.isfinite(v) for v in ks):
        return None
    k = Fraction(ks[0]).limit_denominator(12)
    return k if abs(float(k) - ks[0]) < 1e-6 else None

def pairs(ex):
    out = []
    for x in sorted(ex.free_symbols, key=lambda s: s.name):
        k = degree(ex, x)
        if k is not None and k != 0:
            out.append((x.name, k))
    return out

real_p = {e["id"]: pairs(e["expr"]) for e in eqs}
real = sum(1 for v in real_p.values() if v)
npairs = sum(len(v) for v in real_p.values())
print(f"formulas with at least one power-law variable: {real} of {len(eqs)}; (formula, variable) pairs: {npairs}")
print("exponents:", dict(sorted(Counter(str(k) for v in real_p.values() for _, k in v).items(), key=lambda kv: -kv[1])))

def groups(e):
    tab = {n: tuple(feynman.dim(w)) for n, w in feynman.ASSIGN[e["id"]].items()}
    g = {}
    for n, d in tab.items():
        g.setdefault(d, []).append(n)
    return g

def shuffled(e):
    ex = e["expr"]; g = groups(e)
    syms = {s.name: s for s in ex.free_symbols}
    bydim = {d: [syms[n] for n in names if n in syms] for d, names in g.items()}
    def rec(t):
        if t.is_Symbol:
            for ss in bydim.values():
                if t in ss:
                    return ss[rng.integers(len(ss))]
            return t
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)

nul, nulp = [], []
for _ in range(100):
    c = [pairs(shuffled(e)) for e in eqs]
    nul.append(sum(1 for v in c if v)); nulp.append(sum(len(v) for v in c))
nul, nulp = np.array(nul), np.array(nulp)
print(f"null formulas: mean {nul.mean():.1f}, 95% [{np.percentile(nul,2.5):.0f}, {np.percentile(nul,97.5):.0f}]; real {real}; above: {real > np.percentile(nul,97.5)}")
print(f"null pairs: mean {nulp.mean():.1f}, 95% [{np.percentile(nulp,2.5):.0f}, {np.percentile(nulp,97.5):.0f}]; real {npairs}; above: {npairs > np.percentile(nulp,97.5)}")
