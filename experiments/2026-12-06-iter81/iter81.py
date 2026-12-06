from __future__ import annotations
from collections import Counter
import numpy as np, sympy as sp
from seed import feynman
from seed.corpus import load
from seed.symbols import REGISTRY

TABLE = {(sp.Integer(2), 1), (sp.Integer(1), 2), (sp.Integer(4), 2), (sp.Rational(4, 3), 3), (sp.Integer(4), 1)}

def dimd(corp, i, n):
    try:
        if corp == "F":
            return {b: x for b, x in zip(feynman.BASES, feynman.dim(feynman.ASSIGN[i][n])) if x != 0}
        return {k: x for k, x in REGISTRY[n].dimension.as_dict().items() if x != 0}
    except Exception:
        return None

nodes = []
def scan(corp, i, ex):
    for t in sp.preorder_traversal(ex):
        if not t.is_Mul:
            continue
        s = None; q = sp.Integer(1); pL = 0; timey = False
        for f in t.args:
            b, e = (f.base, f.exp) if f.is_Pow else (f, sp.Integer(1))
            if b == sp.pi:
                s = e
            elif f.is_Rational:
                q *= f
            elif b.is_Symbol and e.is_Rational:
                d = dimd(corp, i, b.name)
                if d is not None:
                    if set(d) == {"L"} and d["L"] == 1:
                        pL += e
                    if set(d) == {"T"} or b.name in ("h",):
                        timey = True
        if s is None:
            continue
        nodes.append({"corp": corp, "id": i, "s": s, "q": q, "pL": pL, "timey": timey, "txt": str(t)[:60]})

for e in feynman.load() + feynman.load_bonus():
    scan("F", e["id"], e["expr"])
for e in load():
    if isinstance(e.rhs, sp.Basic):
        scan("O", e.eid, e.rhs)

def klass(n):
    s = n["s"]
    if s in (1, -1):
        q = abs(n["q"]) if s == 1 else 1 / abs(n["q"])
        n["qn"] = q
        if n["pL"] != 0 and (q, abs(n["pL"])) in TABLE and (n["pL"] > 0) == (s > 0):
            return "G"
        if q == 2 and n["timey"]:
            return "C"
        return "O"
    if (2 * s).is_integer and not s.is_integer:
        return "N"
    if abs(s) >= 2:
        return "P2"
    return "O"

for n in nodes:
    n["k"] = klass(n)
print(f"product nodes with pi: {len(nodes)} in {len({(n['corp'], n['id']) for n in nodes})} formulas")
for corp in ("F", "O"):
    print(corp, dict(Counter(n["k"] for n in nodes if n["corp"] == corp)))
tot = Counter(n["k"] for n in nodes)
print("all:", dict(tot), f"; G+C+N = {tot['G'] + tot['C'] + tot['N']} of {len(nodes)} ({(tot['G'] + tot['C'] + tot['N']) / len(nodes):.0%})")
for k in ("O", "P2"):
    print(k + ":")
    for n in nodes:
        if n["k"] == k:
            print("   ", n["corp"], n["id"], "| q", n["q"], "s", n["s"], "pL", n["pL"], "|", n["txt"])

one = [n for n in nodes if n["s"] in (1, -1)]
def qc(n):
    return "2" if n["qn"] == 2 else "4" if n["qn"] == 4 else "other"
def cc(n):
    a = abs(n["pL"])
    return "L2" if a == 2 else "L1" if a == 1 else "time" if n["timey"] and a == 0 else "none"
Q = [qc(n) for n in one]; C = [cc(n) for n in one]
def chi(Q, C):
    tab = Counter(zip(Q, C)); rq = Counter(Q); rc = Counter(C); N = len(Q)
    return sum((tab.get((a, b), 0) - rq[a] * rc[b] / N) ** 2 / (rq[a] * rc[b] / N) for a in rq for b in rc)
real = chi(Q, C)
rng = np.random.default_rng(20261281)
perm = np.array([chi(list(rng.permutation(Q)), C) for _ in range(10000)])
print("\ncontingency (coefficient x companion):")
for a in ("2", "4", "other"):
    print("  q=" + a, {b: sum(1 for x, y in zip(Q, C) if x == a and y == b) for b in ("L2", "L1", "time", "none")})
print(f"chi-square {real:.1f}; permutation p = {np.mean(perm >= real):.4f}; gate (p < 0.025): {np.mean(perm >= real) < 0.025}")
