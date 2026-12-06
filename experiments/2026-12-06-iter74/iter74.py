from __future__ import annotations
import math
from collections import Counter
from fractions import Fraction
import numpy as np, sympy as sp
from seed.corpus import load
from seed.symbols import REGISTRY

rng = np.random.default_rng(20261274)
eqs = []
for e in load():
    ex = e.rhs
    if not isinstance(ex, sp.Basic) or not ex.free_symbols:
        continue
    eqs.append({"id": e.eid, "expr": ex})

def dimkey(n):
    try:
        return str(REGISTRY[n].dimension)
    except Exception:
        return "?" + n

def groups(e):
    g = {}
    for s in e["expr"].free_symbols:
        g.setdefault(dimkey(s.name), []).append(s.name)
    return g

def numeq(a, b):
    fs = sorted(a.free_symbols | b.free_symbols, key=lambda s: s.name)
    for _ in range(3):
        sub = {s: float(rng.uniform(0.2, 0.9)) for s in fs}
        try:
            x = complex(a.xreplace(sub).evalf()); y = complex(b.xreplace(sub).evalf())
        except Exception:
            return False
        if abs(x - y) > 1e-9 * (1 + abs(x)):
            return False
    return True

def has_sym(e, ex):
    syms = {s.name: s for s in ex.free_symbols}
    for names in groups(e).values():
        names = [n for n in names if n in syms]
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                sw = ex.xreplace({syms[a]: syms[b], syms[b]: syms[a]})
                if sw == ex or numeq(sw, ex):
                    return True
    return False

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

def degree(ex, x):
    fs = sorted(ex.free_symbols, key=lambda s: s.name)
    ks = []
    for _ in range(3):
        base = {s: float(rng.uniform(0.3, 0.9)) for s in fs}
        try:
            f0 = complex(ex.xreplace(base).evalf())
        except Exception:
            return None
        if not (abs(f0) > 1e-12) or not math.isfinite(abs(f0)):
            return None
        r = []
        for lam in (2.0, 3.0, 5.0):
            s2 = dict(base); s2[x] = base[x] * lam
            try:
                q = complex(ex.xreplace(s2).evalf()) / f0
            except Exception:
                return None
            if not math.isfinite(abs(q)) or abs(q.imag) > 1e-9 or q.real <= 0:
                return None
            r.append(math.log(q.real) / math.log(lam))
        if max(r) - min(r) > 1e-6:
            return None
        ks.append(r[0])
    if max(ks) - min(ks) > 1e-6:
        return None
    k = Fraction(ks[0]).limit_denominator(12)
    return k if abs(float(k) - ks[0]) < 1e-6 else None

def pairs(ex):
    return [(x.name, k) for x in sorted(ex.free_symbols, key=lambda s: s.name) if (k := degree(ex, x)) not in (None, 0)]

elig = [e for e in eqs if any(len(v) >= 2 for v in groups(e).values())]
real = [e for e in elig if has_sym(e, e["expr"])]
print(f"own corpus: {len(eqs)} formulas; eligible (two same-dimension variables) {len(elig)}; exchange-symmetric {len(real)}")
nul = np.array([sum(has_sym(e, shuffled(e)) for e in elig) for _ in range(100)])
print(f"exchange null: mean {nul.mean():.1f}, 95% [{np.percentile(nul,2.5):.0f}, {np.percentile(nul,97.5):.0f}]; above: {len(real) > np.percentile(nul,97.5)}")
rp = [pairs(e["expr"]) for e in eqs]
rf = sum(1 for v in rp if v); npairs = sum(len(v) for v in rp)
print(f"power-law in one variable: {rf} of {len(eqs)} formulas; pairs {npairs}; exponents {dict(Counter(str(k) for v in rp for _, k in v).most_common(8))}")
nf, npr = [], []
for _ in range(100):
    c = [pairs(shuffled(e)) for e in eqs]
    nf.append(sum(1 for v in c if v)); npr.append(sum(len(v) for v in c))
nf, npr = np.array(nf), np.array(npr)
print(f"scaling null formulas: mean {nf.mean():.1f}, 95% [{np.percentile(nf,2.5):.0f}, {np.percentile(nf,97.5):.0f}]; above: {rf > np.percentile(nf,97.5)}")
print(f"scaling null pairs: mean {npr.mean():.1f}, 95% [{np.percentile(npr,2.5):.0f}, {np.percentile(npr,97.5):.0f}]; above: {npairs > np.percentile(npr,97.5)}")
