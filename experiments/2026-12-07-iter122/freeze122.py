"""Iteration 122, freeze: the list, the counts and the power table (docs/iterations/iter-122.md, section 4).

Prints counts and hashes of the list of QUDT equations and the power each test has at the size the list has, using the
effect sizes of the first source (the Feynman set). Computes no statistic of the QUDT formulas: only sizes, eligibility
counts and hashes. Run from the repository root:  python -I experiments/2026-12-07-iter122/freeze122.py
"""
import collections
import hashlib
import math
import sys
import warnings
from math import sqrt
from pathlib import Path

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

import sympy as sp

from seed import qudt

# the tree functions of iteration 54, read from the script itself so that nothing is retyped
ns: dict = {}
exec(compile((ROOT / "experiments/2026-12-06-iter54/iter54.py").read_text(encoding="utf-8").split("eq100 = ")[0], "iter54-head", "exec"), ns)
tree, nodes = ns["tree"], ns["nodes"]


def binom_sf(k, n, p):                       # P(X >= k), as in experiments/2026-12-07-analysis120/power.py
    lg = math.lgamma
    return sum(math.exp(lg(n + 1) - lg(i + 1) - lg(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(max(0, k), n + 1))


def power(n, p1, p0, sd0_per_sqrt_n):
    thr = n * p0 + 1.96 * sd0_per_sqrt_n * sqrt(n)
    return binom_sf(math.floor(thr) + 1, n, p1)


def pois_sf(k, lam):
    return 1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(k))


records = qudt.build()
parsed = [r for r in records if r.status == "parsed"]
dimd = [r for r in parsed if r.dimensioned]
hom = [r for r in dimd if r.homogeneous]
inh = [r for r in dimd if not r.homogeneous]
print("FREEZE 122 (module revision 1: D1 read as dimension one; before it 66 dimensioned, after it 88)")
print(f"quantity kinds with a definition holding an equation: {len(records)}")
for k, v in sorted(collections.Counter(r.status for r in records).items(), key=lambda kv: (-kv[1], kv[0])):
    print(f"   {v:4d}  {k}")
print(f"parsed equations (list L): {len(parsed)}; dimensioned: {len(dimd)}; homogeneous (list H): {len(hom)}; inhomogeneous (list I): {len(inh)}")
sha = lambda lines: hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
print("sha256 of sorted kind ids of L:", sha(sorted(r.kind for r in parsed)))
print("sha256 of sorted 'kind<TAB>equation' lines of L:", sha(sorted(f"{r.kind}\t{r.tex}" for r in parsed)))
print("sha256 of sorted kind ids of H:", sha(sorted(r.kind for r in hom)))
print("inhomogeneous (excluded from T1, T5 by rule 6):", sorted(r.kind for r in inh))


def groups(r):
    g = {}
    for s in r.rhs.free_symbols:
        g.setdefault(r.table[s.name], []).append(s.name)
    return g


elig = [r for r in hom if any(len(v) >= 2 for v in groups(r).values())]
trees = [tree(r.rhs) for r in parsed]
total_nodes = sum(nodes(t) for t in trees)
pi_nodes = sum(1 for r in parsed for t in sp.preorder_traversal(r.rhs) if t.is_Mul and t.has(sp.pi))
nvar = collections.Counter(len(r.rhs.free_symbols) for r in parsed)
print(f"\nsizes: T1 eligible (two variables of equal dimension) {len(elig)} of {len(hom)}; T2 nodes {total_nodes} in {len(trees)} trees; "
      f"T3/T4 formulas {len(parsed)}; T5 homogeneous dimensioned {len(hom)}; T6 pi nodes {pi_nodes}")
print("variables per formula:", dict(sorted(nvar.items())))

print("\nPOWER at these sizes, if the effect of the first source were true (gate: above the 97.5th percentile of the null)")
rows = [
    ("T1 exchange symmetry (eligible)", len(elig), 23 / 57, 9.9 / 57, (13 - 7) / (2 * 1.96) / sqrt(57), 16),
    ("T4 power law in some variable", len(parsed), 92 / 120, 85 / 120, (53 - 44) / (2 * 1.96) / sqrt(66), 246),
    ("T5 scaling beyond units", len(hom), 39 / 117, 30.5 / 117, (35 - 26) / (2 * 1.96) / sqrt(117), 136),
    ("T2 shape-level transfer (nodes)", total_nodes, 24 / 488, 1.8 / 488, sqrt(1.8 / 488 * (1 - 1.8 / 488)), 244),
]
print("rule: a test is gated only if its power at the first source's effect is at least 0.80; the size that gives 0.80 is in 'needed'")
print(f"{'test':34s} {'size':>6s} {'needed':>7s} {'power same':>11s} {'power half':>11s}  decision")
for name, n, p1, p0, sd0, need in rows:
    pw = power(n, p1, p0, sd0)
    ph = power(n, p0 + (p1 - p0) / 2, p0, sd0)
    print(f"{name:34s} {n:6d} {need:7d} {pw:11.2f} {ph:11.2f}  {'gated' if pw >= 0.80 else 'not gated: can neither pass nor fail'}")
lam = 4 / 120 * len(parsed)
print(f"\nT3 limit links: Feynman rate 4 per 120 formulas gives {lam:.1f} expected links in {len(parsed)} formulas")
print(f"{'null maximum c':>16s} {'power (links > c)':>18s} {'formulas needed':>16s}  decision")
for c in range(0, 9):
    l = 0.1
    while pois_sf(c + 1, l) < 0.8:
        l += 0.01
    need = round(l * 30)
    print(f"{c:16d} {pois_sf(c + 1, lam):18.2f} {need:16d}  {'gated' if len(parsed) >= need else 'not gated'}")
print(f"T6 pi census: {pi_nodes} pi nodes against 38 needed: not run")
