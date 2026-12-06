from __future__ import annotations
import csv
from collections import Counter
from fractions import Fraction
import sympy as sp
from seed import feynman

rows = list(csv.reader(open("../../data/feynman-units/units.csv", encoding="utf-8-sig")))
hdr = rows[0]
units = {}
for r in rows[1:]:
    if len(r) < 7 or not r[0]:
        continue
    m, s, kg, K, V = [Fraction(x) if x.strip() else Fraction(0) for x in r[2:7]]
    units[r[0]] = (r[1], (kg + V, m + 2 * V, s - 3 * V, -V, K, Fraction(0)))
print(f"authors' units: {len(units)} variable names; header {hdr[:7]}")

eqs = feynman.load()
agree = dis = missing = 0
bad = []
for e in eqs:
    for n, w in feynman.ASSIGN[e["id"]].items():
        if n not in units:
            missing += 1; bad.append((e["id"], n, "missing in units.csv", w)); continue
        mine = tuple(Fraction(x) for x in feynman.dim(w))
        if mine == units[n][1]:
            agree += 1
        else:
            dis += 1; bad.append((e["id"], n, units[n][0], w))
print(f"variable entries (100 equations): agree {agree}, disagree {dis}, name missing {missing}")
c = Counter((u, w) for _, _, u, w in bad)
for (u, w), k in c.most_common(25):
    print(f"   authors' '{u}' vs my '{w}': {k}")

ok = 0; fail = []
for e in eqs:
    names = {s.name for s in e["expr"].free_symbols}
    if any(n not in units for n in names):
        fail.append((e["id"], "variable missing in units.csv: " + str([n for n in names if n not in units]))); continue
    tab = {n: tuple(sp.Rational(x.numerator, x.denominator) for x in units[n][1]) for n in names}
    try:
        feynman.dim_of(e["expr"], tab)
        ok += 1
    except Exception as ex:
        fail.append((e["id"], "inhomogeneous: " + str(ex)[:60]))
print(f"\nhomogeneous under the authors' units: {ok} of {len(eqs)} ({ok / len(eqs):.0%}); gate >= 95%: {ok / len(eqs) >= 0.95}")
for f in fail[:25]:
    print("   ", f)

print("\nall disagreements:")
for eid, n, u, w in bad:
    e = next(x for x in eqs if x["id"] == eid)
    print(f"   {eid:10s} variable {n:8s} authors: {u:26s} mine: {w:10s} | formula: {str(e['expr'])[:60]}")
