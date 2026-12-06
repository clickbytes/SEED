"""Iteration 43: robustness of the physics-vs-other determinacy contrast (held-out split, laws only, strata)."""
from collections import Counter, defaultdict
from math import comb
from seed import determinacy as dt, split
from seed.corpus import load
from seed.corpus.other_sciences import build_all, combined
from seed.equations import Kind
def fisher_one_sided(a, n1, b, n2):
    # P(X >= a) under hypergeometric, X = fixed count in group 1
    K = a + b; N = n1 + n2
    return sum(comb(K, x) * comb(N - K, n1 - x) for x in range(a, min(K, n1) + 1)) / comb(N, n1)
cp = load(); tr, ho = split.partition(cp)
def stats(c, label):
    r = dt.report(c); n = len(r.entries)
    f = r.of(dt.DeterminacyClass.FIXED)
    laws = [d for d in r.entries if d.kind not in (Kind.DEFINITION, Kind.IDENTITY)]
    fl = [d for d in laws if d.cls is dt.DeterminacyClass.FIXED]
    q = sum(d.quantities for d in r.entries)/n; rk = sum(d.rank for d in r.entries)/n
    print(f"{label:<18} n={n:3d} fixed {len(f):3d} ({100*len(f)/n:3.0f}%) laws-only {len(fl)}/{len(laws)} ({100*len(fl)/max(1,len(laws)):3.0f}%) mean q {q:.2f} mean rank {rk:.2f} {dict(Counter(d.cls.value for d in r.entries))}")
    return len(f), n
a = stats(cp, "physics all"); stats(tr, "physics train"); stats(ho, "physics held-out")
for name, c in build_all().items(): stats(c, name)
b = stats(combined(), "other combined")
print("one-sided hypergeometric p (physics fixed share > other):", f"{fisher_one_sided(a[0], a[1], b[0], b[1]):.2e}")
def byq(c):
    out = defaultdict(lambda: [0, 0])
    for d in dt.report(c).entries:
        out[d.quantities][0] += d.cls is dt.DeterminacyClass.FIXED; out[d.quantities][1] += 1
    return {k: tuple(v) for k, v in sorted(out.items())}
def byr(c):
    out = defaultdict(lambda: [0, 0])
    for d in dt.report(c).entries:
        out[d.rank][0] += d.cls is dt.DeterminacyClass.FIXED; out[d.rank][1] += 1
    return {k: tuple(v) for k, v in sorted(out.items())}
print("physics (fixed, total) by #quantities:", byq(cp)); print("other   (fixed, total) by #quantities:", byq(combined()))
print("physics (fixed, total) by dimension rank:", byr(cp)); print("other   (fixed, total) by dimension rank:", byr(combined()))
