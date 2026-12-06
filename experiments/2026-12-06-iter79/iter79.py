from __future__ import annotations
from collections import Counter
import warnings
import numpy as np, sympy as sp
warnings.filterwarnings('ignore')
np.seterr(all='ignore')
from seed import feynman

eqs = feynman.load() + feynman.load_bonus()
rng = np.random.default_rng(20261279)

def dims(e):
    return {n: [float(x) for x in feynman.dim(w)] for n, w in feynman.ASSIGN[e["id"]].items()}

def groups(e):
    g = {}
    for n, d in dims(e).items():
        g.setdefault(tuple(d), []).append(n)
    return g

def extra(ex, e):
    syms = sorted(ex.free_symbols, key=lambda s: s.name)
    n = len(syms)
    if n == 0:
        return None
    dm = dims(e)
    M = np.array([dm[s.name] for s in syms])
    r = np.linalg.matrix_rank(M)
    if ex.has(sp.zoo) or ex.has(sp.nan) or ex.has(sp.oo):
        return None
    try:
        f = sp.lambdify(syms, ex, "numpy")
        gs = [sp.lambdify(syms, sp.diff(ex, s) * s, "numpy") for s in syms]
    except Exception:
        return None
    rows = []
    for _ in range(40):
        pt = rng.uniform(0.3, 1.2, n)
        try:
            fv = complex(f(*pt)); gv = [complex(g(*pt)) for g in gs]
        except Exception:
            continue
        if not all(np.isfinite([fv] + gv)) or any(abs(z.imag) > 1e-9 for z in gv + [fv]):
            continue
        rows.append([z.real for z in gv] + [-fv.real])
    if len(rows) < n + 3:
        return None
    A = np.array(rows)
    A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-300)
    sv = np.linalg.svd(A, compute_uv=False)
    d = int(np.sum(sv < 1e-8 * sv[0])) + max(0, (n + 1) - len(sv))
    return d - r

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

real = [extra(e["expr"], e) for e in eqs]
valid = [x for x in real if x is not None]
c = Counter(valid)
print(f"evaluated {len(valid)} of {len(eqs)} formulas; extra symmetries distribution: {dict(sorted(c.items()))}")
nreal = sum(1 for x in valid if x >= 1)
print(f"formulas with extra >= 1: {nreal}; mean extra {np.mean(valid):.2f}")
nul = []
for _ in range(100):
    xs = [extra(shuffled(e), e) for e in eqs]
    xs = [x for x in xs if x is not None]
    nul.append((sum(1 for x in xs if x >= 1), np.mean(xs)))
cnt = np.array([a for a, _ in nul]); mean = np.array([b for _, b in nul])
print(f"null formulas with extra>=1: mean {cnt.mean():.1f}, 95% [{np.percentile(cnt,2.5):.0f}, {np.percentile(cnt,97.5):.0f}]; above: {nreal > np.percentile(cnt,97.5)}")
print(f"null mean extra: {mean.mean():.2f} [{np.percentile(mean,2.5):.2f}, {np.percentile(mean,97.5):.2f}]; real {np.mean(valid):.2f}")

mono = [e["id"] for e, x in zip(eqs, real) if x is not None and x >= 1 and sp.Mul(*[a for a in sp.Mul.make_args(e["expr"])]).is_Mul and all(a.is_Pow or a.is_Symbol or a.is_number for a in sp.Mul.make_args(e["expr"]))]
print(f"of the {nreal} formulas with extra >= 1, pure monomials (products of powers): {len(mono)}; others: {nreal - len(mono)}")
print("non-monomial examples:", [e["id"] + ":" + str(x) for e, x in zip(eqs, real) if x is not None and x >= 1 and e["id"] not in mono][:12])
