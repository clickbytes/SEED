"""History analysis, as registered in docs/iterations/iter-110.md."""
import csv, random, statistics as st
from pathlib import Path
from collections import Counter
from math import comb
ROOT = Path(__file__).resolve().parents[2]
rows = {int(r["iter"]): r for r in csv.DictReader(open(ROOT / "docs/history/ledger.csv", encoding="utf-8"))}
errs = list(csv.DictReader(open(ROOT / "docs/history/errors.csv", encoding="utf-8")))
R = [6,8,23,30,40,41,46,53,55,74,75,76,87,91,92,94,99,101]
rng = random.Random(20261207)
# A
pool = [i for i in rows if rows[i]["outcome"] in ("confirmed","gate_failed","corrected")]
def share(S): return sum(rows[i]["outcome"] == "confirmed" for i in S) / len(S)
inR = [i for i in R if i in pool]; out = [i for i in pool if i not in R]
print(f"A. R rows {len(inR)}: confirmed {share(inR):.0%} ({sum(rows[i]['outcome']=='confirmed' for i in inR)}/{len(inR)}); others {len(out)}: confirmed {share(out):.0%}")
print("   R classes:", dict(Counter(rows[i]["outcome"] for i in inR)))
obs = share(inR); n = len(inR); lower = 0
for _ in range(10000):
    s = rng.sample(pool, n); lower += share(s) <= obs
print(f"   permutation P(share <= observed) = {lower/10000:.4f}")
# B
lag = [int(e["lag_iterations"]) for e in errs]
print(f"B. errors {len(errs)}; median lag {st.median(lag)}; found within 1 iteration: {sum(l<=1 for l in lag)} of {len(lag)}")
by = {}
for e in errs: by.setdefault(e["catcher"], []).append(int(e["lag_iterations"]))
for k, v in sorted(by.items()): print(f"   {k:18s} n={len(v):2d} lags {sorted(v)}  median {st.median(v)}")
print("   lag > 5:", [(e['id'], e['lag_iterations'], e['catcher']) for e in errs if int(e['lag_iterations']) > 5])
# C
for lo, hi in ((1,36),(37,72),(73,108)):
    S = [i for i in range(lo, hi+1) if rows[i]["outcome"] in ("confirmed","gate_failed","corrected","negative")]
    bad = sum(rows[i]["outcome"] in ("gate_failed","corrected") for i in S)
    print(f"C. block {lo}-{hi}: {bad} of {len(S)} gate_failed+corrected = {bad/len(S):.0%}; confirmed {sum(rows[i]['outcome']=='confirmed' for i in S)}")
# D
def fisher(a,b,c,d):
    n=a+b+c+d; r1=a+b; c1=a+c
    def p(x): return comb(r1,x)*comb(n-r1,c1-x)/comb(n,c1)
    p0=p(a); return sum(p(x) for x in range(max(0,c1-(n-r1)),min(r1,c1)+1) if p(x)<=p0+1e-12)
conf = [i for i in rows if rows[i]["outcome"] == "confirmed"]
yes_n = sum(1 for i in conf if rows[i]["null"]=="True" and rows[i]["claim_survives"]=="yes"); tot_n = sum(1 for i in conf if rows[i]["null"]=="True")
yes_o = sum(1 for i in conf if rows[i]["null"]=="False" and rows[i]["claim_survives"]=="yes"); tot_o = sum(1 for i in conf if rows[i]["null"]=="False")
print(f"D. confirmed rows with null word: {yes_n}/{tot_n} survive unchanged; without: {yes_o}/{tot_o}; Fisher p = {fisher(yes_n,tot_n-yes_n,yes_o,tot_o-yes_o):.3f}")
# E
cls = Counter(rows[i]["outcome"] for i in rows)
cor = [i for i in rows if rows[i]["outcome"] == "corrected"]
print("E. corrected rows:", cor)
prev = Counter(rows[i-1]["outcome"] for i in cor if i > 1)
prev3 = Counter(rows[j]["outcome"] for i in cor for j in (i-3,i-2,i-1) if j >= 1)
print("   previous iteration:", dict(prev)); print("   three before:", dict(prev3))
tot = sum(cls.values()); print("   overall frequencies:", {k: round(v/tot,2) for k, v in cls.items()})
