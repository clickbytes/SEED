"""Iteration 113: universe-independent skeleton vs named universal constants, as registered in docs/iterations/iter-113.md."""
import csv, math, re, sys
from pathlib import Path
from math import comb, gamma, pi, sin, sqrt
ROOT = Path(__file__).resolve().parents[2]
rows = []
for f in ("FeynmanEquations.csv", "BonusEquations.csv"):
    for r in csv.DictReader(open(ROOT / "data/feynman-units" / f, encoding="utf-8-sig")):
        if r.get("Formula"): rows.append((f[:3], r["Filename"], r["Formula"]))
print(f"formulas: {len(rows)} ({sum(1 for r in rows if r[0]=='Fey')} Feynman + {sum(1 for r in rows if r[0]=='Bon')} bonus)")
CONST = {"c", "G", "h", "hbar", "kb", "epsilon", "el_ct"}
tok = lambda s: set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", s))
info = []
for src, name, fm in rows:
    t = tok(fm); info.append((name, fm, "pi" in t, t & CONST))
# 1. reach
from collections import Counter
cnt = Counter(c for _, _, _, cs in info for c in cs)
with_c = sum(bool(cs) for *_, cs in info)
print(f"\n1. formulas with at least one named universal constant: {with_c} of {len(info)} ({with_c/len(info):.0%})")
print("   per constant:", dict(cnt.most_common()))
print(f"   distinct constants used: {len(cnt)} of the 7 listed; by physics: speed of light, Newton G, Planck, Boltzmann, electric constant = 5 of the 28 inputs/conventions")
nconst = Counter(len(cs) for *_, cs in info); print("   formulas by number of named constants:", dict(sorted(nconst.items())))
# 2. where pi lives
pif = [x for x in info if x[2]]
free = sum(not x[3] for x in pif)
print(f"\n2. formulas with pi: {len(pif)}; of them without any named constant: {free} ({free/len(pif):.0%})  [registered expectation: at least 50%]")
# 3. association
def fisher_greater(a, b, c, d):
    n = a + b + c + d; r1 = a + b; c1 = a + c
    return sum(comb(r1, x) * comb(n - r1, c1 - x) for x in range(a, min(r1, c1) + 1)) / comb(n, c1)
def assoc(clist, label):
    S = set(clist)
    a = sum(x[2] and bool(x[3] & S) for x in info); b = sum((not x[2]) and bool(x[3] & S) for x in info)
    c_ = sum(x[2] and not (x[3] & S) for x in info); d = sum((not x[2]) and not (x[3] & S) for x in info)
    print(f"   {label:38s} pi with constant {a}/{a+b} = {a/(a+b) if a+b else float('nan'):.0%}; pi without {c_}/{c_+d} = {c_/(c_+d):.0%}; one-sided Fisher p = {fisher_greater(a,b,c_,d):.4f}")
print("\n3. does pi go with the named constants?")
assoc({"epsilon", "el_ct", "G", "h", "hbar"}, "full list (eps, el_ct, G, h, hbar)")
assoc({"c", "kb"}, "control (c, kb)")
print("4. convention check:")
assoc({"G", "h", "hbar"}, "without eps and el_ct (G, h, hbar)")
assoc({"epsilon", "el_ct"}, "electric constants only")
assoc({"G"}, "G only"); assoc({"h", "hbar"}, "h, hbar only")
print("\nformulas with pi and no constant (first 12):", [n for n, _, p, cs in info if p and not cs][:12])
# analytic part
print("\nAnalytic: sphere surface in n dimensions = 2 pi^(n/2) / Gamma(n/2)")
for n in (2, 3, 4, 5):
    s = 2 * pi ** (n / 2) / gamma(n / 2); ref = {2: 2*pi, 3: 4*pi, 4: 2*pi**2, 5: 8*pi**2/3}[n]
    print(f"   n={n}: {s:.6f} (closed form {ref:.6f}); power of pi = {n/2}")
for k in (0.0, 1e-6, 1.0):
    r = 0.7
    circ = 2 * pi * r if k == 0 else 2 * pi * sin(sqrt(k) * r) / sqrt(k)
    print(f"   curvature k={k}: circumference/radius = {circ/r:.6f} (flat value {2*pi:.6f}): pi unchanged, ratio changes")
