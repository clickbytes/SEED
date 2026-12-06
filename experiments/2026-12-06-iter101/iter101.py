from __future__ import annotations
import csv, random, re, warnings
from fractions import Fraction
import numpy as np, sympy as sp
warnings.filterwarnings("ignore")
from seed import feynman

CONSTS = {"G", "c", "h", "kb", "epsilon", "hbar"}
rows = list(csv.reader(open("../../data/feynman-units/units.csv", encoding="utf-8-sig")))
U = {}
for r in rows[1:]:
    if len(r) >= 7 and r[0]:
        m, s, kg, K, V = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
        U[r[0]] = np.array([float(x) for x in (kg + V, m + 2 * V, s - 3 * V, -V, K)])
def parse(f):
    ids = set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", f)) - {"sin","cos","tan","exp","log","sqrt","arccos","arcsin","ln","pi"}
    return sp.sympify(f, locals={n: sp.Symbol(n, positive=True) for n in ids})
laws = [[s.name for s in e["expr"].free_symbols] + [e["output"]] for e in feynman.load()]
laws = [sorted(set(l)) for l in laws]
bon = [parse(r["Formula"]) for r in csv.DictReader(open("../../data/feynman-units/BonusEquations.csv", encoding="utf-8-sig")) if r["Formula"].strip()]
bon_laws = [sorted({s.name for s in ex.free_symbols}) for ex in bon]
def k_of(names, remove=False):
    names = [n for n in names if n in U]
    if remove:
        cs = [U[n] for n in names if n in CONSTS]; rest = [U[n] for n in names if n not in CONSTS]
        if not rest: return 0
        base = np.linalg.matrix_rank(np.array(cs).T) if cs else 0
        return len(rest) - (np.linalg.matrix_rank(np.array(rest + cs).T) - base)
    return len(names) - np.linalg.matrix_rank(np.array([U[n] for n in names]).T)
def share(ks):
    ks = np.array(ks); pos = ks >= 1
    return float((ks[pos] == 1).mean()) if pos.any() else 0.0
for label, corp in (("100 Feynman", laws), ("120 (with bonus)", laws + bon_laws)):
    pool = sorted({n for l in corp for n in l if n in U})
    for rl, remove in (("(a) as given", False), ("(b) constants set to 1", True)):
        rng = random.Random(20261301)
        real = share([k_of(l, remove) for l in corp])
        dist = np.array([share([k_of(rng.sample(pool, len(l)), remove) for l in corp]) for _ in range(400)])
        lo, hi = np.percentile(dist, [2.5, 97.5])
        print(f"{label} {rl}: real unit-fixed share {real:.1%}; null mean {dist.mean():.1%}, 2.5-97.5% [{lo:.1%}, {hi:.1%}]; real minus null {100*(real-dist.mean()):+.1f} points; below 2.5th pct: {real < lo}")
