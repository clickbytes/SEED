from __future__ import annotations
import numpy as np, sympy as sp
from seed import feynman

eqs = feynman.load() + feynman.load_bonus()
rng = np.random.default_rng(20261266)

def groups(e):
    tab = {n: feynman.dim(w) for n, w in feynman.ASSIGN[e["id"]].items()}
    g = {}
    for n, d in tab.items():
        g.setdefault(tuple(d), []).append(n)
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

def symmetric(ex, names):
    syms = {s.name: s for s in ex.free_symbols}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a in syms and b in syms:
                sw = ex.xreplace({syms[a]: syms[b], syms[b]: syms[a]})
                if sw == ex or numeq(sw, ex):
                    return True
    return False

def has_sym(e, ex):
    for names in groups(e).values():
        if len(names) >= 2 and symmetric(ex, names):
            return True
    return False

eligible = [e for e in eqs if any(len(v) >= 2 for v in groups(e).values())]
real = [e for e in eligible if has_sym(e, e["expr"])]
print(f"formulas with a pair of same-dimension variables: {len(eligible)} of {len(eqs)}; symmetric: {len(real)}")
print("symmetric:", [e["id"] for e in real])

def shuffled(e):
    ex = e["expr"]; g = groups(e)
    syms = {s.name: s for s in ex.free_symbols}
    bydim = {}
    for d, names in g.items():
        bydim[d] = [syms[n] for n in names if n in syms]
    rep = {}
    def rec(t):
        if t.is_Symbol:
            for d, ss in bydim.items():
                if t in ss:
                    return ss[rng.integers(len(ss))]
            return t
        if not t.args:
            return t
        return t.func(*[rec(a) for a in t.args])
    return rec(ex)

null = []
for _ in range(100):
    null.append(sum(has_sym(e, shuffled(e)) for e in eligible))
null = np.array(null)
print(f"null (occurrence-level shuffle within dimension, 100 runs): mean {null.mean():.1f}, 95% [{np.percentile(null,2.5):.0f}, {np.percentile(null,97.5):.0f}]; real {len(real)}; above: {len(real) > np.percentile(null,97.5)}")
