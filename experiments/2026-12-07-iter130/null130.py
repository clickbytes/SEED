"""Iteration 130, part A: larger nulls for F006 (iteration 61) and F007, F008 (iteration 99).

Plan: docs/iterations/iter-130.md. Procedures copied from iter61.py and iter99.py; changes: more draws,
sorted iteration over sets, one spawned generator per draw.
Run: python null130.py f006|f007|f008 [workers]
"""
from __future__ import annotations

import csv
import re
import sys
import time
import warnings
from collections import Counter
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import sympy as sp

from seed import feynman

warnings.filterwarnings("ignore")
np.seterr(all="ignore")
ROOT = Path(__file__).resolve().parents[2]
SEED = 2026130
RNG = np.random.default_rng(SEED)  # replaced per draw in the workers

# ---------------------------------------------------------------- F006 (iteration 61)
EQS = feynman.load() + feynman.load_bonus()
USE = Counter(n for e in EQS for n in e["variables"])
NAMES = sorted(USE)
W = np.array([USE[n] for n in NAMES], dtype=float)
IDS = [e["id"] for e in EQS]


def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 20 else None


def links(exprs, ids):
    pool = {}
    for i, ex in zip(ids, exprs):
        pool.setdefault(sp.srepr(ex), []).append(i)
    out = []
    for i, ex in zip(ids, exprs):
        for z in sorted(ex.free_symbols, key=lambda s: s.name):
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or not r.free_symbols:
                    continue
                hit = [a for a in pool.get(sp.srepr(r), []) if a != i]
                if hit:
                    out.append((i, z.name, d, hit[0], str(r)[:60]))
    return out


def f006_draw(ss):
    rng = np.random.default_rng(ss)
    ex2 = []
    for e in EQS:
        ex = e["expr"]
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        pick = rng.choice(len(NAMES), size=len(syms), replace=False, p=W / W.sum())
        ex2.append(ex.xreplace({s: sp.Symbol(NAMES[k], positive=True) for s, k in zip(syms, pick)}))
    return len(links(ex2, IDS))


# ---------------------------------------------------------------- F007, F008 (iteration 99)
U = {}
for r in list(csv.reader(open(ROOT / "data/feynman-units/units.csv", encoding="utf-8-sig")))[1:]:
    if len(r) >= 7 and r[0]:
        m, s, kg, K, V = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
        U[r[0]] = (kg + V, m + 2 * V, s - 3 * V, -V, K, Fraction(0))


def parse(f):
    ids = set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", f)) - {"sin", "cos", "tan", "exp", "log", "sqrt", "arccos", "arcsin", "ln", "pi"}
    return sp.sympify(f, locals={n: sp.Symbol(n, positive=True) for n in sorted(ids)})


FEYN = [(e["id"], e["expr"]) for e in feynman.load()]
BON = list(csv.DictReader(open(ROOT / "data/feynman-units/BonusEquations.csv", encoding="utf-8-sig")))
BONUS = [(r["Filename"] + ":" + r["Name"][:18], parse(r["Formula"])) for r in BON if r["Formula"].strip()]


def fsyms(ex):
    return sorted(ex.free_symbols, key=lambda s: s.name)


def hom(ex):
    if any(s.name not in U for s in ex.free_symbols):
        return None
    try:
        feynman.dim_of(ex, {s.name: tuple(sp.Rational(x.numerator, x.denominator) for x in U[s.name]) for s in ex.free_symbols})
        return True
    except Exception:
        return False


FORMS = [(i, ex) for i, ex in FEYN if hom(ex)] + [(i, ex) for i, ex in BONUS if hom(ex)]


def numeq(a, b):
    fs = sorted(a.free_symbols | b.free_symbols, key=lambda s: s.name)
    for _ in range(3):
        sub = {s: float(RNG.uniform(1.1, 1.9)) for s in fs}
        try:
            x = complex(a.xreplace(sub).evalf()); y = complex(b.xreplace(sub).evalf())
        except Exception:
            return False
        if abs(x - y) > 1e-8 * (1 + abs(x)):
            return False
    return True


def groups(ex):
    g = {}
    for s in fsyms(ex):
        g.setdefault(U[s.name], []).append(s.name)
    return g


def has_sym(ex):
    syms = {s.name: s for s in ex.free_symbols}
    for names in groups(ex).values():
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                sw = ex.xreplace({syms[a]: syms[b], syms[b]: syms[a]})
                if sw == ex or numeq(sw, ex):
                    return True
    return False


def shuffled(ex):
    g = groups(ex); syms = {s.name: s for s in ex.free_symbols}
    bydim = {d: [syms[n] for n in names] for d, names in g.items()}

    def rec(t):
        if t.is_Symbol:
            for ss in bydim.values():
                if t in ss:
                    return ss[RNG.integers(len(ss))]
            return t
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)


def extra(ex):
    syms = fsyms(ex); n = len(syms)
    if n == 0 or ex.has(sp.zoo) or ex.has(sp.nan):
        return None
    M = np.array([[float(x) for x in U[s.name]] for s in syms]); r = np.linalg.matrix_rank(M)
    try:
        f = sp.lambdify(syms, ex, "numpy"); gs = [sp.lambdify(syms, sp.diff(ex, s) * s, "numpy") for s in syms]
    except Exception:
        return None
    A = []
    for _ in range(40):
        pt = RNG.uniform(0.3, 1.2, n)
        try:
            fv = complex(f(*pt)); gv = [complex(g(*pt)) for g in gs]
        except Exception:
            continue
        if not all(np.isfinite([fv] + gv)) or any(abs(z.imag) > 1e-9 for z in gv + [fv]):
            continue
        A.append([z.real for z in gv] + [-fv.real])
    if len(A) < n + 3:
        return None
    A = np.array(A); A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-300)
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * sv[0])) + max(0, (n + 1) - len(sv)) - r


ELIG = [(i, ex) for i, ex in FORMS if any(len(v) >= 2 for v in groups(ex).values())]


def f007_draw(ss):
    global RNG
    RNG = np.random.default_rng(ss)
    ex_n = sum(has_sym(shuffled(ex)) for _, ex in ELIG)
    xs = [extra(shuffled(ex)) for _, ex in FORMS]
    return ex_n, sum(1 for x in xs if x is not None and x >= 1)


LENGTH = tuple(Fraction(x) for x in (0, 1, 0, 0, 0, 0)); TIME = tuple(Fraction(x) for x in (0, 0, 1, 0, 0, 0))
FREQ = tuple(Fraction(x) for x in (0, 0, -1, 0, 0, 0)); HPL = tuple(Fraction(x) for x in (1, 2, -1, 0, 0, 0))
TABLE = {(sp.Integer(2), 1), (sp.Integer(1), 2), (sp.Integer(4), 2), (sp.Rational(4, 3), 3), (sp.Integer(4), 1)}


def pi_tables():
    nodes = []
    for i, ex in FORMS:
        for t in sp.preorder_traversal(ex):
            if not t.is_Mul or not t.has(sp.pi):
                continue
            s = None; q = sp.Integer(1); pL = 0; timey = False
            for f in t.args:
                b, e = (f.base, f.exp) if f.is_Pow else (f, sp.Integer(1))
                if b == sp.pi:
                    s = e
                elif f.is_Rational:
                    q *= f
                elif b.is_Symbol and e.is_Rational:
                    d = U.get(b.name)
                    if d == LENGTH:
                        pL += e
                    if d in (TIME, FREQ, HPL):
                        timey = True
            if s is not None:
                nodes.append((i, s, q, pL, timey))
    one = []
    for i, s, q, pL, timey in nodes:
        if s in (1, -1):
            one.append((abs(q) if s == 1 else 1 / abs(q), pL, timey))
    Q = ["2" if qn == 2 else "4" if qn == 4 else "other" for qn, _, _ in one]
    C = ["L2" if abs(pL) == 2 else "L1" if abs(pL) == 1 else "time" if timey else "none" for _, pL, timey in one]
    return len(nodes), Q, C


def chi(Q, C):
    tab = Counter(zip(Q, C)); rq = Counter(Q); rc = Counter(C); N = len(Q)
    return sum((tab.get((a, b), 0) - rq[a] * rc[b] / N) ** 2 / (rq[a] * rc[b] / N) for a in rq for b in rc) if N else 0


if __name__ == "__main__":
    part = sys.argv[1]; workers = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    t0 = time.time()
    if part == "f006":
        real = links([e["expr"] for e in EQS], IDS)
        print(f"F006 observed: {len(real)} links among {len(EQS)} formulas (stored: 4); S-G0: {'met' if len(real) == 4 else 'NOT met'}")
        for l in real:
            print("   ", l)
        N = 1000
        with Pool(workers) as p:
            null = p.map(f006_draw, np.random.SeedSequence(SEED).spawn(N), chunksize=5)
        null = np.array(null); k = int(np.sum(null >= len(real)))
        print(f"null ({N} relabellings): distribution {dict(sorted(Counter(null.tolist()).items()))}; mean {null.mean():.3f}; max {null.max()}")
        print(f"draws with at least {len(real)} links: {k}; p = {(1 + k) / (N + 1):.4f}; S-G1 (p < 0.01): {'met' if (1 + k) / (N + 1) < 0.01 else 'NOT met'}")
    elif part == "f007":
        RNG = np.random.default_rng(SEED)
        real_ex = sum(has_sym(ex) for _, ex in ELIG)
        xr = [extra(ex) for _, ex in FORMS]; xr = [x for x in xr if x is not None]; nreal = sum(1 for x in xr if x >= 1)
        print(f"F007 observed: exchange symmetry {real_ex} of {len(ELIG)} (stored: 23 of 57); scaling beyond units {nreal} of {len(xr)} (stored: 39 of 117); S-G0: {'met' if (real_ex, len(ELIG), nreal, len(xr)) == (23, 57, 39, 117) else 'NOT met'}")
        N = 1000
        with Pool(workers) as p:
            res = np.array(p.map(f007_draw, np.random.SeedSequence(SEED + 1).spawn(N), chunksize=10))
        for name, col, obs, gate in (("exchange symmetry", 0, real_ex, "S-G2"), ("scaling beyond units", 1, nreal, "S-G3")):
            v = res[:, col]; k = int(np.sum(v >= obs)); pv = (1 + k) / (N + 1)
            print(f"{name}: null ({N} draws) mean {v.mean():.2f}, sd {v.std(ddof=1):.2f}, 2.5% {np.percentile(v, 2.5):.0f}, 97.5% {np.percentile(v, 97.5):.0f}, 99% {np.percentile(v, 99):.0f}, max {v.max()}")
            print(f"   draws at or above {obs}: {k}; p = {pv:.4f}; {gate} (p < 0.01): {'met' if pv < 0.01 else 'NOT met'}")
    elif part == "f008":
        n, Q, C = pi_tables()
        real_chi = chi(Q, C); rng = np.random.default_rng(SEED + 2); N = 100000
        Qa = np.array(Q); k = 0
        for _ in range(N):
            if chi(list(rng.permutation(Qa)), C) >= real_chi - 1e-12:
                k += 1
        pv = (1 + k) / (N + 1)
        print(f"F008 observed: {n} pi nodes; coefficient x companion on {len(Q)} nodes, chi-square {real_chi:.1f} (stored: 20.8 on 35); S-G0: {'met' if round(real_chi, 1) == 20.8 and len(Q) == 35 else 'NOT met'}")
        print(f"permutations {N}: at or above {k}; p = {pv:.5f}; S-G4 (p < 0.01): {'met' if pv < 0.01 else 'NOT met'}")
    print(f"time {time.time() - t0:.0f} s; workers {workers}")
