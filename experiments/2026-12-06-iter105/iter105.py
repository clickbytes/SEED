"""Iteration 105: pi in n dimensions; which pi of formulas encode n = 3."""
from __future__ import annotations
import csv, re, warnings
from collections import Counter
from fractions import Fraction
import numpy as np, sympy as sp
warnings.filterwarnings("ignore")
from seed import feynman
n = sp.Symbol("n", positive=True, integer=True)
pi = sp.pi
S = lambda k: 2 * pi**sp.Rational(k, 2) / sp.gamma(sp.Rational(k, 2))
V = lambda k: pi**sp.Rational(k, 2) / sp.gamma(sp.Rational(k, 2) + 1)
def split(e):
    e = sp.nsimplify(sp.simplify(e))
    s = sp.Integer(0); q = e
    for k in [sp.Rational(j, 2) for j in range(-16, 17)]:
        r = sp.simplify(e / pi**k)
        if r.is_Rational:
            return r, k
    return e, None
print("1. Templates in n dimensions (coefficient = rational x pi^power, or not reducible)\n")
print(f"{'n':>2} {'sphere surface S_(n-1)':>24} {'ball volume V_n':>18} {'potential (n-2)S':>18} {'Maxwell S(1/2pi)^(n/2)':>24} {'black body':>26}")
for k in range(1, 7):
    cols = []
    for ex in (S(k), V(k), (k - 2) * S(k), S(k) * (1 / (2 * pi))**sp.Rational(k, 2), (k - 1) * S(k) * sp.gamma(k + 1) * sp.zeta(k + 1) / (2 * pi)**k):
        r, p = split(ex)
        cols.append(f"{r} pi^{p}" if p is not None else str(sp.nsimplify(ex))[:24])
    print(f"{k:>2} {cols[0]:>24} {cols[1]:>18} {cols[2]:>18} {cols[3]:>24} {cols[4]:>26}")

# templates as (q, s, p): node value q * pi^s accompanies length^p
T = {}
for k in range(1, 7):
    for name, ex, p in (("surface", S(k), k - 1), ("volume", V(k), k), ("potential", (k - 2) * S(k), k - 2)):
        r, s = split(ex)
        if s is not None and r != 0:
            T.setdefault((abs(r), s, p), set()).add((k, name))
    T.setdefault(("any", sp.Rational(k, 2), None), set()).add((k, "Gaussian pi^(n/2)"))
# ---- corpus nodes, as in iteration 99
rows = list(csv.reader(open("../../data/feynman-units/units.csv", encoding="utf-8-sig")))
U = {}
for r in rows[1:]:
    if len(r) >= 7 and r[0]:
        m, s_, kg, K, Vv = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
        U[r[0]] = (kg + Vv, m + 2 * Vv, s_ - 3 * Vv, -Vv, K, Fraction(0))
def parse(f):
    ids = set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", f)) - {"sin", "cos", "tan", "exp", "log", "sqrt", "arccos", "arcsin", "ln", "pi"}
    return sp.sympify(f, locals={x: sp.Symbol(x, positive=True) for x in ids})
forms = [(e["id"], e["expr"]) for e in feynman.load()]
forms += [(r["Filename"], parse(r["Formula"])) for r in csv.DictReader(open("../../data/feynman-units/BonusEquations.csv", encoding="utf-8-sig")) if r["Formula"].strip()]
LEN = (0, 1, 0, 0, 0, 0); TIMEY = {(0, 0, 1, 0, 0, 0), (0, 0, -1, 0, 0, 0), (1, 2, -1, 0, 0, 0)}
nodes = []
for fid, ex in forms:
    for t in sp.preorder_traversal(ex):
        if not t.is_Mul or not t.has(pi): continue
        s = None; q = sp.Integer(1); pL = sp.Integer(0); timey = False
        for f in t.args:
            b, e = (f.base, f.exp) if f.is_Pow else (f, sp.Integer(1))
            if b == pi: s = e
            elif f.is_Rational: q *= f
            elif b.is_Symbol and e.is_Rational:
                d = tuple(int(x) if x.denominator == 1 else x for x in U.get(b.name, ()))
                if d == LEN: pL += e
                if d in TIMEY: timey = True
        if s is not None: nodes.append((fid, q, s, pL, timey, str(t)[:60]))
def fits(q, s, pL):
    out = set()
    qa, sa, pa = abs(q), s, pL
    for (tq, ts, tp), lab in T.items():
        if tq == "any":
            if (sa == ts or -sa == ts) and not sa.is_integer: out |= {k for k, _ in lab}
            continue
        for sign in (1, -1):        # node may carry the template or its reciprocal
            if sa * sign == ts and (tq == (qa if sign == 1 else 1 / qa)) and pa * sign == tp and tp != 0:
                out |= {k for k, _ in lab}
    return out
print("\n2. Corpus: pi nodes of the 120 Feynman + bonus formulas")
res = []
for fid, q, s, pL, timey, txt in nodes:
    f = fits(q, s, pL)
    cyc = (s in (1, -1) and (abs(q) == 2 or abs(1 / q) == 2) and timey and pL == 0)
    res.append((fid, f, cyc, txt))
c = Counter()
for fid, f, cyc, txt in res:
    key = "cycle (2 pi with time, no length)" if (cyc and not f) else ("no template" if not f else "n = " + ",".join(map(str, sorted(f))))
    c[key] += 1
for k, v in c.most_common(): print(f"   {k:38s} {v}")
fit_any = [r for r in res if r[1]]
fit23 = sum(1 for r in fit_any if r[1] & {2, 3}); only_other = [r for r in fit_any if not (r[1] & {2, 3})]
print(f"\n   nodes fitting a template: {len(fit_any)}; at n = 2 or 3: {fit23}; only at other n: {len(only_other)}")
for r in only_other: print("     against:", r[0], r[3], "n =", sorted(r[1]))
print("   nodes fitting at n = 3:", sum(1 for r in fit_any if 3 in r[1]), "; at n = 2 only:", sum(1 for r in fit_any if r[1] & {2, 3} == {2}))
for r in fit_any[:60]: print(f"     {r[0]:10s} n={sorted(r[1])}  {r[3]}")
rng = np.random.default_rng(20261305)
qs = [q for _, q, _, _, _, _ in nodes]
null = []
for _ in range(10000):
    perm = rng.permutation(len(qs))
    null.append(sum(1 for i, (fid, q, s, pL, timey, txt) in enumerate(nodes) if fits(qs[perm[i]], s, pL) & {2, 3}))
null = np.array(null)
print(f"\n   null (coefficients permuted): mean {null.mean():.1f}, 97.5% {np.percentile(null, 97.5):.0f}; real {fit23}; gate met: {fit23 > np.percentile(null, 97.5)}; p = {np.mean(null >= fit23):.4f}")
print("\n   nodes fitting no template (and not the cycle rule):")
for fid, f, cyc, txt in res:
    if not f and not cyc: print(f"     {fid:10s} {txt}")
print("   cycle nodes:")
for fid, f, cyc, txt in res:
    if cyc and not f: print(f"     {fid:10s} {txt}")

# ---- post hoc reading (b), written after seeing the unfit list: h -> 2 pi hbar; S_(n-1) may accompany epsilon or G (Gauss-law constant)
print("\n3. POST HOC reading (b): h written as 2 pi hbar; S_(n-1) (and 2 S_(n-1) for G) may accompany epsilon or G")
hb = sp.Symbol("hbar", positive=True)
EPSG = {"epsilon", "G"}
def nodes_of(ex):
    out = []
    for t in sp.preorder_traversal(ex):
        if not t.is_Mul or not t.has(pi): continue
        s = None; q = sp.Integer(1); pL = sp.Integer(0); timey = False; eg = False
        for f in t.args:
            b, e = (f.base, f.exp) if f.is_Pow else (f, sp.Integer(1))
            if b == pi: s = e
            elif f.is_Rational: q *= f
            elif b.is_Symbol and e.is_Rational:
                d = tuple(int(x) if x.denominator == 1 else x for x in U.get(b.name, U.get("h") if b.name == "hbar" else ()))
                if d == LEN: pL += e
                if d in TIMEY: timey = True
                if b.name in EPSG: eg = True
        if s is not None: out.append((q, s, pL, timey, eg, str(t)[:60]))
    return out
def fits_b(q, s, pL, eg):
    f = fits(q, s, pL)
    if not f and eg:
        for k in range(1, 7):
            r, ss = split(S(k))
            for mult in (1, 2):
                if (abs(q) == mult * r and s == ss) or (abs(1 / q) == mult * r and s == -ss): f.add(k)
    return f
cb = Counter(); fitb = []; left = []
total_b = 0
for fid, ex in forms:
    exb = sp.expand_power_base(ex.xreplace({sp.Symbol("h", positive=True): 2 * pi * hb}), force=True)
    for q, s, pL, timey, eg, txt in nodes_of(exb):
        total_b += 1
        f = fits_b(q, s, pL, eg)
        if f: fitb.append((fid, f, txt)); cb["n = " + ",".join(map(str, sorted(f)))] += 1
        elif s in (1, -1) and timey: cb["cycle"] += 1
        else: cb["no template"] += 1; left.append((fid, txt))
print(f"   pi nodes after h -> 2 pi hbar: {total_b}")
for k, v in cb.most_common(): print(f"   {k:20s} {v}")
for fid, txt in left: print(f"     still unfit: {fid:10s} {txt}")
