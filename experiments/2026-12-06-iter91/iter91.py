from __future__ import annotations
import json, time, warnings
from collections import Counter
import numpy as np, sympy as sp
warnings.filterwarnings("ignore")

FUNCS = {"sin", "cos", "tan", "exp", "log", "sqrt", "ln", "sinh", "cosh", "tanh", "asin", "acos", "atan", "Abs", "Derivative", "Integral", "Subs", "Function", "Symbol"}
def safe_sympify(text):
    import re as _re
    ids = set(_re.findall(r"[A-Za-z][A-Za-z0-9_]*", text)) - FUNCS
    loc = {n: sp.Symbol(n, positive=True) for n in ids}
    return sp.sympify(text, locals=loc)
rows = json.load(open("equations-wikipedia.json", encoding="utf-8"))
eqs = []
for r in rows:
    try:
        rhs = safe_sympify(r["rhs"]); lhs = safe_sympify(r["lhs"])
    except Exception:
        continue
    if rhs.has(sp.Function) or rhs.atoms(sp.Derivative) or rhs.atoms(sp.Integral) or rhs.atoms(sp.Subs):
        continue
    if any(isinstance(a, sp.core.function.AppliedUndef) for a in rhs.atoms(sp.Function)):
        continue
    if lhs in rhs.free_symbols:
        continue
    eqs.append((r["page"], r["tex"], lhs, rhs))
print(f"external equations after mechanical filters: {len(eqs)}")

# ---- A: limit links
def lim(ex, z, d):
    t0 = time.time()
    try:
        r = sp.limit(ex, z, sp.oo if d == "oo" else 0, "+")
    except Exception:
        return None
    return r if time.time() - t0 < 10 else None
def links(exprs):
    pool = {}
    for i, ex in enumerate(exprs):
        pool.setdefault(sp.srepr(ex), []).append(i)
    out = []
    for i, ex in enumerate(exprs):
        for z in sorted(ex.free_symbols, key=lambda s: s.name):
            for d in ("oo", "0"):
                r = lim(ex, z, d)
                if r is None or r.is_number or r.has(sp.zoo) or r.has(sp.nan) or not r.free_symbols:
                    continue
                hit = [j for j in pool.get(sp.srepr(r), []) if j != i]
                if hit:
                    out.append((i, z.name, d, hit[0]))
    return out
exprs = [e[3] for e in eqs]
real = links(exprs)
print("A: real links:", len(real))
for i, z, d, j in real:
    print("   ", eqs[i][2], "=", str(eqs[i][3])[:40], f"[{z} -> {d}]  gives  ", eqs[j][2], "=", str(eqs[j][3])[:40])
use = Counter(n.name for ex in exprs for n in ex.free_symbols)
names = sorted(use); w = np.array([use[n] for n in names], dtype=float)
rng = np.random.default_rng(20261291)
nul = []
for _ in range(15):
    ex2 = []
    for ex in exprs:
        syms = sorted(ex.free_symbols, key=lambda s: s.name)
        pick = rng.choice(len(names), size=len(syms), replace=False, p=w / w.sum())
        ex2.append(ex.xreplace({s: sp.Symbol(names[k], positive=True) for s, k in zip(syms, pick)}))
    nul.append(len(links(ex2)))
print(f"   null (15 relabellings): {nul}; max {max(nul)}; gate (real above null max): {len(real) > max(nul)}")

# ---- B: pi census
LEN = {"r", "R", "d", "l", "L"}; TIME = {"t", "T", "omega", "nu", "f", "h"}
nodes = []
for pg, tex, lhs, ex in eqs:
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
                if b.name in LEN: pL += e
                if b.name in TIME: timey = True
        if s is None:
            continue
        nodes.append((pg, str(lhs), s, q, pL, timey, str(t)[:50]))
TABLE = {(sp.Integer(2), 1), (sp.Integer(1), 2), (sp.Integer(4), 2), (sp.Rational(4, 3), 3), (sp.Integer(4), 1)}
def klass(n):
    pg, lhs, s, q, pL, timey, txt = n
    if s in (1, -1):
        qn = abs(q) if s == 1 else 1 / abs(q)
        if pL != 0 and (qn, abs(pL)) in TABLE and (pL > 0) == (s > 0): return "G", qn
        if qn == 2 and timey: return "C", qn
        return "O", qn
    if (2 * s).is_integer and not s.is_integer: return "N", None
    return ("P2" if abs(s) >= 2 else "O"), None
ks = [klass(n) for n in nodes]
print(f"\nB: pi nodes: {len(nodes)}; classes {dict(Counter(k for k, _ in ks))}")
share = sum(1 for k, _ in ks if k in ("G", "C", "N")) / max(1, len(nodes))
print(f"   classified share: {share:.0%} (gate >= 51%)")
for n, (k, qn) in zip(nodes, ks):
    print("    ", k, "|", n[1], "=", n[6], "| q", qn, "pL", n[4], "timey", n[5])
one = [(n, qn) for n, (k, qn) in zip(nodes, ks) if qn is not None]
def qc(qn): return "2" if qn == 2 else "4" if qn == 4 else "other"
def cc(n): a = abs(n[4]); return "L2" if a == 2 else "L1" if a == 1 else "time" if n[5] else "none"
Q = [qc(qn) for n, qn in one]; C = [cc(n) for n, qn in one]
def chi(Q, C):
    tab = Counter(zip(Q, C)); rq = Counter(Q); rc = Counter(C); N = len(Q)
    return sum((tab.get((a, b), 0) - rq[a] * rc[b] / N) ** 2 / (rq[a] * rc[b] / N) for a in rq for b in rc) if N else 0
real_chi = chi(Q, C)
perm = np.array([chi(list(rng.permutation(Q)), C) for _ in range(10000)])
print(f"   chi-square {real_chi:.1f}; permutation p = {np.mean(perm >= real_chi):.4f} (n = {len(one)}); gate p < 0.025: {np.mean(perm >= real_chi) < 0.025}")

# ---- C: power law share
def powerlaw(ex):
    fs = sorted(ex.free_symbols, key=lambda s: s.name)
    for x in fs:
        ks = []
        for _ in range(3):
            base = {s: float(rng.uniform(0.3, 0.9)) for s in fs}
            try:
                f0 = complex(ex.xreplace(base).evalf())
                rr = []
                for lam in (2.0, 3.0, 5.0):
                    s2 = dict(base); s2[x] = base[x] * lam
                    q = complex(ex.xreplace(s2).evalf()) / f0
                    if abs(q.imag) > 1e-9 or q.real <= 0 or not np.isfinite(q.real): raise ValueError
                    rr.append(np.log(q.real) / np.log(lam))
            except Exception:
                ks = None; break
            if max(rr) - min(rr) > 1e-6: ks = None; break
            ks.append(rr[0])
        if ks and max(ks) - min(ks) < 1e-6 and abs(ks[0]) > 1e-6:
            return True
    return False
rp = sum(powerlaw(ex) for ex in exprs)
def shuffled(ex):
    ss = sorted(ex.free_symbols, key=lambda s: s.name)
    def rec(t):
        if t.is_Symbol: return ss[rng.integers(len(ss))]
        return t.func(*[rec(a) for a in t.args]) if t.args else t
    return rec(ex)
nl = []
for _ in range(100):
    c = 0
    for ex in exprs:
        e2 = shuffled(ex)
        if e2.free_symbols and not (e2.has(sp.zoo) or e2.has(sp.nan)):
            c += powerlaw(e2)
    nl.append(c)
nl = np.array(nl)
print(f"\nC: pure power law in some variable: {rp} of {len(exprs)}; null mean {nl.mean():.1f}, 95% [{np.percentile(nl,2.5):.0f}, {np.percentile(nl,97.5):.0f}]; gate (above 97.5th): {rp > np.percentile(nl,97.5)}")
