"""Iteration 122, preparation (docs/iterations/iter-122.md, sections 2 and 3): counts only, no statistic of the formulas.

Prints the planted-recovery rate (G1), the status of every quantity kind with a definition, the dimension and homogeneity
counts (G1c, G1d) and, with --sample SEED, the 30 equations of the audit sample (G1b) for reading by the analyst.
"""
import collections
import random
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests"))

import sympy as sp

from seed import qudt
import test_qudt

# G1
ok = 0
miss = []
for tex, glossed, rhs, lhs in test_qudt.PLANTED:
    try:
        res = qudt.parse(test_qudt.L(tex), set(glossed))
        good = res is not None and res[0] == lhs and sp.simplify(res[1] - test_qudt._expected(rhs)) == 0
    except Exception:
        good = False
    ok += good
    if not good:
        miss.append(tex)
print(f"G1 planted: {ok} of {len(test_qudt.PLANTED)} recovered ({ok / len(test_qudt.PLANTED):.0%}); misses: {miss}")

kinds = qudt.load_kinds()
records = qudt.build(kinds)
print(f"quantity kinds: {len(kinds)}; with a definition holding an equation: {len(records)}")
status = collections.Counter(r.status.split(":")[0] for r in records)
print("status:", dict(status))
reasons = collections.Counter(r.status for r in records if r.status.startswith(("skip", "fail")))
print("skip and fail reasons:", dict(reasons.most_common(30)))
parsed = [r for r in records if r.status == "parsed"]
dimd = [r for r in parsed if r.dimensioned]
hom = [r for r in dimd if r.homogeneous]
print(f"parsed: {len(parsed)}; dimensioned (every symbol mapped, both vectors readable): {len(dimd)}; homogeneous among them: {len(hom)} "
      f"({len(hom) / max(1, len(dimd)):.0%}); inhomogeneous: {len(dimd) - len(hom)}")
print(f"G1c (at least 90% homogeneous): {len(hom) / max(1, len(dimd)) >= 0.9}; G1d (at least 33 dimensioned homogeneous): {len(hom) >= 33}")
unm = collections.Counter(p for r in parsed if not r.dimensioned for n, p in r.gloss.items() if n in {s.name for s in r.rhs.free_symbols})
print("parsed but not dimensioned: ", len(parsed) - len(dimd), "| most frequent glosses involved:", unm.most_common(8))
nsym = collections.Counter(len(r.rhs.free_symbols) for r in parsed)
print("number of variables on the right-hand side:", dict(sorted(nsym.items())))
print("with pi:", sum(1 for r in parsed if r.rhs.has(sp.pi)))

if "--sample" in sys.argv:
    seed = int(sys.argv[sys.argv.index("--sample") + 1])
    rng = random.Random(seed)
    for r in rng.sample(parsed, min(30, len(parsed))):
        print(f"[{r.kind}]\n   tex: {r.tex}\n   parsed: {r.lhs} = {r.rhs}\n   dimensioned: {r.dimensioned}, homogeneous: {r.homogeneous}")
if "--inhomogeneous" in sys.argv:
    for r in dimd:
        if not r.homogeneous:
            print(f"[{r.kind}] {r.tex}  ->  {r.lhs} = {r.rhs}")
if "--fails" in sys.argv:
    for r in records:
        if r.status.startswith("fail"):
            print(f"[{r.kind}] {r.status}: {r.tex[:110]}")
