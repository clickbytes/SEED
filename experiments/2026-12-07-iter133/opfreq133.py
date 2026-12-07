"""Iteration 133 addendum (post hoc), instrument check (review-128 item 5): count operators of the Constantin et al. corpora with their conventions
(arXiv 2408.11065v2, section II and Table I) and compare with their per-formula 'complexity' column and Table I.
Conventions read in the paper: nullary x (variable), a (number), c (physical or mathematical constant); unary
functions, neg, pow2/pow3/pow4 for small integer powers; binary mult, div, add, subtract, pow.
Run: python -I experiments/2026-12-07-iter133/opfreq133.py data/physics-formulae-patterns"""
import ast, csv, sys
from collections import Counter
from pathlib import Path

DATA = Path(sys.argv[1])
COL = {"Wiki": 2, "Inflation": 2, "Feynman": 3}
CPLX = {"Wiki": 6, "Inflation": 6, "Feynman": 7}
CONST = {"pi"}   # mathematical constant named in the formulas; physical constants cannot be told apart from variables without the authors' table
BIN = {ast.Add: "add", ast.Sub: "subtract", ast.Mult: "mult", ast.Div: "div"}

def count(node, cnt):
    if isinstance(node, ast.Expression):
        return count(node.body, cnt)
    if isinstance(node, ast.Constant):
        cnt["a"] += 1; return
    if isinstance(node, ast.Name):
        cnt["c" if node.id in CONST else "x"] += 1; return
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        if isinstance(node.operand, ast.Constant):
            cnt["a"] += 1; return            # a negative number is one number
        cnt["neg"] += 1; count(node.operand, cnt); return
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        e = node.right
        if isinstance(e, ast.Constant) and e.value in (2, 3, 4):
            cnt[f"pow{e.value}"] += 1; count(node.left, cnt); return
        cnt["pow"] += 1; count(node.left, cnt); count(e, cnt); return
    if isinstance(node, ast.BinOp):
        cnt[BIN[type(node.op)]] += 1; count(node.left, cnt); count(node.right, cnt); return
    if isinstance(node, ast.Call):
        cnt[node.func.id] += 1
        for a in node.args: count(a, cnt)
        return
    raise ValueError(ast.dump(node)[:80])

for name in ("Feynman", "Wiki", "Inflation"):
    rows = list(csv.reader((DATA / f"{name}.csv").read_text(encoding="utf-8-sig").splitlines(), delimiter=";"))[1:]
    tot = Counter(); match = n = bad = 0; diffs = Counter(); miss = []
    for r in rows:
        if len(r) <= COL[name] or not r[COL[name]].strip():
            continue
        f = r[COL[name]].strip().replace("lambda", "lam")
        try:
            tree = ast.parse(f, mode="eval")
        except SyntaxError:
            bad += 1; continue
        c = Counter(); count(tree, c); n += 1; tot += c
        try:
            theirs = int(r[CPLX[name]])
        except (ValueError, IndexError):
            continue
        d = sum(c.values()) - theirs; diffs[d] += 1
        if d == 0: match += 1
        elif len(miss) < 4: miss.append((r[0] or r[1], f[:60], sum(c.values()), theirs))
    N = sum(tot.values())
    print(f"{name}: parsed {n} (syntax errors {bad}); operator instances {N}; types {len(tot)}; complexity equal to the authors' column: {match} of {sum(diffs.values())}; differences {dict(sorted(diffs.items()))}")
    for m in miss: print("    differs:", m)
    print("    ranked:", ", ".join(f"{k} {v / N:.3f}" for k, v in tot.most_common(12)))

print("\nRANK-FREQUENCY LAW (operators of all arities, x and c merged since they cannot be told apart here)")
import math
import numpy as np
def fitlaw(freq):
    f = np.array(sorted(freq, reverse=True), float); r = np.arange(1, len(f) + 1)
    out = {}
    for lab, X in (("exponential  ln f = a - b r", r), ("Zipf (power) ln f = a - b ln r", np.log(r))):
        A = np.vstack([np.ones_like(X), X]).T; coef, res, *_ = np.linalg.lstsq(A, np.log(f), rcond=None)
        rss = float(((A @ coef - np.log(f)) ** 2).sum()); out[lab] = (coef[1], rss)
    return len(f), out
for name in ("Feynman", "Wiki", "Inflation"):
    rows = list(csv.reader((DATA / f"{name}.csv").read_text(encoding="utf-8-sig").splitlines(), delimiter=";"))[1:]
    tot = Counter()
    for r in rows:
        if len(r) <= COL[name] or not r[COL[name]].strip(): continue
        try: t = ast.parse(r[COL[name]].strip().replace("lambda", "lam"), mode="eval")
        except SyntaxError: continue
        c = Counter(); count(t, c); tot += c
    tot["x"] += tot.pop("c", 0)
    k, out = fitlaw([v / sum(tot.values()) for v in tot.values()])
    s = "; ".join(f"{lab}: slope {b:.3f}, residual sum {rss:.2f}" for lab, (b, rss) in out.items())
    better = min(out, key=lambda l: out[l][1]).split()[0]
    print(f"   {name:9s} ({k} types): {s}  -> smaller residual: {better}")

print("\nTABLE I OF THE PAPER AGAINST THIS COUNT (x and c merged on both sides; the paper's corpora are the full ones:")
print("Wikipedia 78 expressions where the release has 41; Encyclopaedia Inflationaris 70 where 64 parse here)")
# Transcribed from Table I of arXiv 2408.11065v2; one symbol is garbled in the text extraction and is read as sqrt.
TABLE1 = {
    "Feynman": dict(x=.30, mult=.22, div=.12, a=.099, c=.083, pow2=.067, subtract=.031, add=.026, sqrt=.015, cos=.0094,
                    sin=.0094, exp=.0085, neg=.0077, pow3=.0043),
    "Wiki": dict(x=.34, div=.16, mult=.15, a=.10, add=.049, subtract=.045, c=.042, pow2=.035, pow=.024, neg=.0095,
                 exp=.0083, log=.0083, cos=.0072, pow3=.0048, sqrt=.0048),
    "Inflation": dict(x=.26, mult=.16, a=.12, div=.12, pow4=.059, c=.051, subtract=.043, add=.041, pow2=.033, pow=.022,
                      exp=.019, sqrt=.018, neg=.016, log=.012),
}
for name in ("Feynman", "Wiki", "Inflation"):
    rows = list(csv.reader((DATA / f"{name}.csv").read_text(encoding="utf-8-sig").splitlines(), delimiter=";"))[1:]
    tot = Counter()
    for r in rows:
        if len(r) <= COL[name] or not r[COL[name]].strip(): continue
        try: t = ast.parse(r[COL[name]].strip().replace("lambda", "lam"), mode="eval")
        except SyntaxError: continue
        c = Counter(); count(t, c); tot += c
    tot["x"] += tot.pop("c", 0); N = sum(tot.values())
    theirs = dict(TABLE1[name]); theirs["x"] += theirs.pop("c")
    devs = {k: tot[k] / N / v - 1 for k, v in theirs.items() if v >= 0.01}
    worst = max(devs, key=lambda k: abs(devs[k]))
    print(f"   {name:9s}: " + ", ".join(f"{k} {tot[k] / N:.3f}/{v:.3f}" for k, v in sorted(theirs.items(), key=lambda kv: -kv[1]) if v >= 0.01)
          + f"  (ours/theirs); largest relative difference among frequencies >= 0.01: {worst} {devs[worst]:+.0%}")
