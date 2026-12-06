from __future__ import annotations
import re
import numpy as np, sympy as sp
src = open("../2026-12-06-iter70/iter70.py", encoding="utf-8").read().split("def find(")[0]
ns = {}
exec(compile(src, "iter70-head", "exec"), ns)
CORPUS, D, t = ns["CORPUS"], ns["D"], ns["t"]
rng = np.random.default_rng(20261278)

def to_symbols(L, coords):
    q = [sp.Symbol("q%d" % i) for i in range(len(coords))]
    v = [sp.Symbol("v%d" % i) for i in range(len(coords))]
    L0 = L.subs({D(c): v[i] for i, c in enumerate(coords)})
    L0 = L0.subs({c: q[i] for i, c in enumerate(coords)})
    return L0, q, v

def cyclic(L0, q, v=None):
    return sum(1 for i, s in enumerate(q) if sp.simplify(sp.diff(L0, s)) == 0 and (v is None or sp.diff(L0, v[i]) != 0))

def redraw(L0, q, v):
    n = len(q)
    def rec(e):
        if e in q or e in v:
            j = int(rng.integers(n))
            return (q if e in q else v)[j]
        return e.func(*[rec(a) for a in e.args]) if e.args else e
    return rec(L0)

real_total, multi, rows = 0, [], []
for name, (L, coords, exp) in CORPUS.items():
    L0, q, v = to_symbols(L, coords)
    c = cyclic(L0, q)
    real_total += c
    if len(coords) >= 2:
        multi.append((name, L0, q, v, c))
print("real cyclic coordinates:", real_total, "; in multi-coordinate systems:", sum(m[4] for m in multi), "of", sum(len(m[2]) for m in multi), "coordinates")
nul = []
for _ in range(200):
    nul.append(sum(cyclic(redraw(L0, q, v), q) for _, L0, q, v, _ in multi))
nul = np.array(nul)
r = sum(m[4] for m in multi)
print(f"null (occurrence-level redraw within system, 200 runs): mean {nul.mean():.1f}, 95% [{np.percentile(nul,2.5):.0f}, {np.percentile(nul,97.5):.0f}]; real {r}; above: {r > np.percentile(nul,97.5)}")

print("reading (b), added after (a) showed the null was flawed (a coordinate that disappears from the redrawn L counts as cyclic): only coordinates whose velocity still appears are counted")
rb = sum(cyclic(L0, q, v) for _, L0, q, v, _ in multi)
nb = np.array([sum(cyclic(redraw(L0, q, v), q, v) for _, L0, q, v, _ in multi) for _ in range(200)])
print(f"real {rb}; null mean {nb.mean():.1f}, 95% [{np.percentile(nb,2.5):.0f}, {np.percentile(nb,97.5):.0f}]; above: {rb > np.percentile(nb,97.5)}")
