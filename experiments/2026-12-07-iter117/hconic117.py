"""Iteration 117, as registered in docs/iterations/iter-117.md."""
import csv, re
from math import comb
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
units = {}
for r in csv.DictReader(open(ROOT / "data/feynman-units/units.csv", encoding="utf-8-sig")):
    if r["Variable"]: units[r["Variable"]] = r["Units"]
rows = []
for f in ("FeynmanEquations.csv", "BonusEquations.csv"):
    for r in csv.DictReader(open(ROOT / "data/feynman-units" / f, encoding="utf-8-sig")):
        if r.get("Formula"): rows.append((r["Filename"], r["Formula"]))
tokens = lambda s: set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", s))
def classify(fm):
    t = tokens(fm)
    vel_other = [v for v in t if v != "c" and units.get(v) == "Velocity"]
    return dict(pi="pi" in t, boost=("c" in t and bool(vel_other)), ctrl=("c" in t and not vel_other),
                trig=bool(re.search(r"\b(sin|cos|tan)\(", fm)))
info = [(n, fm, classify(fm)) for n, fm in rows]
def fisher_less(a, b, c, d):                              # P(X <= a), X = pi count in group 1, hypergeometric
    n = a + b + c + d; r1 = a + b; c1 = a + c
    return sum(comb(r1, x) * comb(n - r1, c1 - x) for x in range(max(0, c1 - (n - r1)), a + 1)) / comb(n, c1)
def fisher_two(a, b, c, d):
    n = a + b + c + d; r1 = a + b; c1 = a + c
    p0 = comb(r1, a) * comb(n - r1, c1 - a) / comb(n, c1)
    return sum(comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1)
               if comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1) <= p0 + 1e-12)
def table(g1, g2):
    a = sum(x[2]["pi"] for x in g1); b = len(g1) - a; c = sum(x[2]["pi"] for x in g2); d = len(g2) - c
    return a, b, c, d
BOOST = [x for x in info if x[2]["boost"]]; REST = [x for x in info if not x[2]["boost"]]; CTRL = [x for x in info if x[2]["ctrl"]]
TRIG = [x for x in info if x[2]["trig"]]; NOTRIG = [x for x in info if not x[2]["trig"]]
base = sum(x[2]["pi"] for x in info) / len(info)
print(f"120 formulas, base rate of pi: {base:.0%}")
print(f"BOOST: {len(BOOST)} formulas: {[n for n, _, _ in BOOST]}")
for n, fm, c_ in BOOST: print(f"   {n:9s} {fm}")
a, b, c, d = table(BOOST, REST)
print(f"\n1. pi in BOOST {a}/{a+b} = {a/(a+b):.0%}; in the rest {c}/{c+d} = {c/(c+d):.0%}; one-sided Fisher (BOOST lower) p = {fisher_less(a,b,c,d):.4f}")
print(f"   probability that a group of {len(BOOST)} drawn at random has no pi: {comb(len(info) - sum(x[2]['pi'] for x in info), len(BOOST)) / comb(len(info), len(BOOST)):.3f}")
a, b, c, d = table(BOOST, CTRL)
print(f"2. BOOST {a}/{a+b} = {a/(a+b):.0%} against CONTROL-c ({len(CTRL)} formulas) {c}/{c+d} = {c/(c+d):.0%}; one-sided Fisher p = {fisher_less(a,b,c,d):.4f}")
print("   CONTROL-c formulas with pi:", [n for n, _, c_ in CTRL if c_["pi"]])
a, b, c, d = table(TRIG, NOTRIG)
print(f"3. TRIG ({len(TRIG)} formulas) pi {a}/{a+b} = {a/(a+b):.0%}; others {c}/{c+d} = {c/(c+d):.0%}; two-sided Fisher p = {fisher_two(a,b,c,d):.4f}")
print("   TRIG formulas:", [(n, c_['pi']) for n, _, c_ in TRIG])

# ---- post hoc confound check (added after seeing the result; labelled so in the report) ----
print("\n4. [post hoc] domain-matched control: mechanics-type formulas (Feynman volume I) without BOOST")
I_non = [x for x in info if x[0].startswith("I.") and not x[2]["boost"]]
I_boost = [x for x in info if x[0].startswith("I.") and x[2]["boost"]]
a, b, c, d = table(I_boost, I_non)
print(f"   volume I: BOOST {a}/{a+b}; non-BOOST {c}/{c+d} = {c/(c+d):.0%}; one-sided Fisher p = {fisher_less(a,b,c,d):.4f}")
print("   the only BOOST formula with pi, II.21.32 =", [fm for n, fm, _ in BOOST if n == "II.21.32"][0], "(Coulomb 1/(4 pi epsilon r) times a (1 - v/c) factor)")
no_pi = [x for x in BOOST if x[0] != "II.21.32"]
print(f"   BOOST without II.21.32: {len(no_pi)} formulas, pi in {sum(x[2]['pi'] for x in no_pi)}")
