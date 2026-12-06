from __future__ import annotations
import csv, warnings
from collections import Counter
from fractions import Fraction
import numpy as np, sympy as sp
warnings.filterwarnings("ignore"); np.seterr(all="ignore")
from seed import feynman

# ---- authors' units
rows = list(csv.reader(open("../../data/feynman-units/units.csv", encoding="utf-8-sig")))
U = {}
for r in rows[1:]:
    if len(r) >= 7 and r[0]:
        m, s, kg, K, V = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
        U[r[0]] = (kg + V, m + 2 * V, s - 3 * V, -V, K, Fraction(0))
def sym(name): return sp.Symbol(name, positive=True)
def parse(f):
    ids = set(__import__("re").findall(r"[A-Za-z][A-Za-z0-9_]*", f)) - {"sin", "cos", "tan", "exp", "log", "sqrt", "arccos", "arcsin", "ln", "pi"}
    return sp.sympify(f, locals={n: sym(n) for n in ids})

feyn = [(e["id"], e["expr"]) for e in feynman.load()]
bon = list(csv.DictReader(open("../../data/feynman-units/BonusEquations.csv", encoding="utf-8-sig")))
bonus = [(r["Filename"] + ":" + r["Name"][:18], parse(r["Formula"])) for r in bon if r["Formula"].strip()]
print(f"dataset bonus formulas: {len(bonus)}")

# ---- step 1: compare with my transcription
mine = {e["id"]: e["expr"] for e in feynman.load_bonus()}
print("my bonus ids:", list(mine)[:3], "...", len(mine))
def numeq(a, b, rng):
    fs = sorted(a.free_symbols | b.free_symbols, key=lambda s: s.name)
    for _ in range(3):
        sub = {s: float(rng.uniform(1.1, 1.9)) for s in fs}
        try:
            x = complex(a.xreplace(sub).evalf()); y = complex(b.xreplace(sub).evalf())
        except Exception:
            return False
        if abs(x - y) > 1e-8 * (1 + abs(x)):
            return False
    return True
rng = np.random.default_rng(20261299)
def shape(ex):
    def rec(t):
        if t.is_Symbol: return "S"
        if not t.args: return str(t)
        return type(t).__name__ + "(" + ",".join(sorted(rec(a) for a in t.args)) + ")"
    return rec(ex), len(ex.free_symbols)
mine_shapes = {}
for mid, mex in mine.items():
    mine_shapes.setdefault(shape(mex), []).append(mid)
matched = 0; unmatched = []
for bid, bex in bonus:
    h = mine_shapes.get(shape(bex))
    if h: matched += 1
    else: unmatched.append((bid, str(bex)[:60]))
print(f"step 1 (shape and number of variables, names erased; the first attempt compared rows in the wrong order and is discarded): dataset formulas with a same-shape formula among mine: {matched} of {len(bonus)}")
for u in unmatched: print("   no same-shape formula of mine:", u)
# ---- step 2: homogeneity of bonus under authors' units
def dimtab(ex):
    return {s.name: tuple(sp.Rational(x.numerator, x.denominator) for x in U[s.name]) for s in ex.free_symbols}
def hom(ex):
    if any(s.name not in U for s in ex.free_symbols):
        return None
    try:
        feynman.dim_of(ex, dimtab(ex)); return True
    except Exception:
        return False
res = [(i, hom(ex)) for i, ex in bonus]
okb = sum(1 for _, r in res if r); miss = [i for i, r in res if r is None]
print(f"step 2: dataset bonus formulas homogeneous under authors' units: {okb} of {len(bonus)}; variable missing in units.csv: {miss}")
for i, r in res:
    if r is False:
        print("   inhomogeneous:", i)

# ---- step 3: tests on 120 with authors' dims
forms = [(i, ex) for i, ex in feyn if hom(ex)] + [(i, ex) for i, ex in bonus if hom(ex)]
print(f"\nstep 3 corpus: {len(forms)} formulas homogeneous with all variables in units.csv")
def groups(ex):
    g = {}
    for s in ex.free_symbols:
        g.setdefault(U[s.name], []).append(s.name)
    return g
def numeq2(a, b):
    return numeq(a, b, rng)
def has_sym(ex):
    syms = {s.name: s for s in ex.free_symbols}
    for names in groups(ex).values():
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                sw = ex.xreplace({syms[a]: syms[b], syms[b]: syms[a]})
                if sw == ex or numeq2(sw, ex):
                    return True
    return False
def shuffled(ex):
    g = groups(ex); syms = {s.name: s for s in ex.free_symbols}
    bydim = {d: [syms[n] for n in names] for d, names in g.items()}
    def rec(t):
        if t.is_Symbol:
            for ss in bydim.values():
                if t in ss: return ss[rng.integers(len(ss))]
            return t
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)
elig = [(i, ex) for i, ex in forms if any(len(v) >= 2 for v in groups(ex).values())]
real_ex = sum(has_sym(ex) for _, ex in elig)
nul = np.array([sum(has_sym(shuffled(ex)) for _, ex in elig) for _ in range(100)])
print(f"exchange symmetry: {real_ex} of {len(elig)} eligible; null mean {nul.mean():.1f}, 95% [{np.percentile(nul,2.5):.0f}, {np.percentile(nul,97.5):.0f}]; above: {real_ex > np.percentile(nul,97.5)}   (earlier: 21 vs 8.7 [5, 14])")

def extra(ex):
    syms = sorted(ex.free_symbols, key=lambda s: s.name); n = len(syms)
    if n == 0 or ex.has(sp.zoo) or ex.has(sp.nan): return None
    M = np.array([[float(x) for x in U[s.name]] for s in syms]); r = np.linalg.matrix_rank(M)
    try:
        f = sp.lambdify(syms, ex, "numpy"); gs = [sp.lambdify(syms, sp.diff(ex, s) * s, "numpy") for s in syms]
    except Exception:
        return None
    A = []
    for _ in range(40):
        pt = rng.uniform(0.3, 1.2, n)
        try:
            fv = complex(f(*pt)); gv = [complex(g(*pt)) for g in gs]
        except Exception:
            continue
        if not all(np.isfinite([fv] + gv)) or any(abs(z.imag) > 1e-9 for z in gv + [fv]): continue
        A.append([z.real for z in gv] + [-fv.real])
    if len(A) < n + 3: return None
    A = np.array(A); A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-300)
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * sv[0])) + max(0, (n + 1) - len(sv)) - r
ex_real = [extra(ex) for _, ex in forms]; ex_real = [x for x in ex_real if x is not None]
nreal = sum(1 for x in ex_real if x >= 1)
nn = []
for _ in range(100):
    xs = [extra(shuffled(ex)) for _, ex in forms]; nn.append(sum(1 for x in xs if x is not None and x >= 1))
nn = np.array(nn)
print(f"scaling beyond units: {nreal} of {len(ex_real)} formulas with extra >= 1; null mean {nn.mean():.1f}, 95% [{np.percentile(nn,2.5):.0f}, {np.percentile(nn,97.5):.0f}]; above: {nreal > np.percentile(nn,97.5)}   (earlier: 40 vs 31.2 [27, 35])")

# ---- pi census
LENGTH = tuple(Fraction(x) for x in (0, 1, 0, 0, 0, 0)); TIME = tuple(Fraction(x) for x in (0, 0, 1, 0, 0, 0)); FREQ = tuple(Fraction(x) for x in (0, 0, -1, 0, 0, 0)); HPL = tuple(Fraction(x) for x in (1, 2, -1, 0, 0, 0))
TABLE = {(sp.Integer(2), 1), (sp.Integer(1), 2), (sp.Integer(4), 2), (sp.Rational(4, 3), 3), (sp.Integer(4), 1)}
nodes = []
for i, ex in forms:
    for t in sp.preorder_traversal(ex):
        if not t.is_Mul or not t.has(sp.pi): continue
        s = None; q = sp.Integer(1); pL = 0; timey = False
        for f in t.args:
            b, e = (f.base, f.exp) if f.is_Pow else (f, sp.Integer(1))
            if b == sp.pi: s = e
            elif f.is_Rational: q *= f
            elif b.is_Symbol and e.is_Rational:
                d = U.get(b.name)
                if d == LENGTH: pL += e
                if d in (TIME, FREQ, HPL): timey = True
        if s is not None: nodes.append((i, s, q, pL, timey, str(t)[:50]))
def klass(n):
    i, s, q, pL, timey, txt = n
    if s in (1, -1):
        qn = abs(q) if s == 1 else 1 / abs(q)
        if pL != 0 and (qn, abs(pL)) in TABLE and (pL > 0) == (s > 0): return "G", qn
        if qn == 2 and timey: return "C", qn
        return "O", qn
    if (2 * s).is_integer and not s.is_integer: return "N", None
    return ("P2" if abs(s) >= 2 else "O"), None
ks = [klass(n) for n in nodes]
share = sum(1 for k, _ in ks if k in ("G", "C", "N")) / max(1, len(nodes))
print(f"\npi nodes {len(nodes)}: {dict(Counter(k for k, _ in ks))}; classified share {share:.0%} (gate >= 51%; earlier 35 of 69 = 51% with the own corpus included)")
one = [(n, qn) for n, (k, qn) in zip(nodes, ks) if qn is not None]
qc = lambda qn: "2" if qn == 2 else "4" if qn == 4 else "other"
def cc(n):
    a = abs(n[3]); return "L2" if a == 2 else "L1" if a == 1 else "time" if n[4] else "none"
Q = [qc(qn) for n, qn in one]; C = [cc(n) for n, qn in one]
def chi(Q, C):
    tab = Counter(zip(Q, C)); rq = Counter(Q); rc = Counter(C); N = len(Q)
    return sum((tab.get((a, b), 0) - rq[a] * rc[b] / N) ** 2 / (rq[a] * rc[b] / N) for a in rq for b in rc) if N else 0
real_chi = chi(Q, C); perm = np.array([chi(list(rng.permutation(Q)), C) for _ in range(10000)])
print(f"coefficient x companion: chi-square {real_chi:.1f}, permutation p = {np.mean(perm >= real_chi):.4f} (n = {len(one)}); gate p < 0.025: {np.mean(perm >= real_chi) < 0.025}   (earlier p < 0.0001)")
