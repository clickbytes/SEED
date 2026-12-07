"""Power of the replication tests of F005-F008: what the Wikipedia run could have shown, and how large a second source must be.

Descriptive, for docs/analysis-120.md; not a gate. Effect sizes are those of the first source (the Feynman set), which
overstates them if the first result was partly luck; a 'half effect' column is given for that reason.
Model: the null count scales as a binomial-like variable whose spread is taken from the reported null interval;
the gate is 'observed above the 97.5th percentile of the null'.
"""
import math
from math import comb, sqrt
def binom_sf(k, n, p):                       # P(X >= k)
    lg = math.lgamma
    return sum(math.exp(lg(n + 1) - lg(i + 1) - lg(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(max(0, k), n + 1))
def power(n, p1, p0, sd0_per_sqrt_n):
    thr = n * p0 + 1.96 * sd0_per_sqrt_n * sqrt(n)        # 97.5th percentile of the null at size n
    return binom_sf(math.floor(thr) + 1, n, p1)
def n_needed(p1, p0, sd0, target=0.8):
    for n in range(5, 20001):
        if power(n, p1, p0, sd0) >= target and power(n + 1, p1, p0, sd0) >= target and power(n + 2, p1, p0, sd0) >= target: return n
    return None
tests = [  # name, observed k, n, null mean, null interval, eligible share of formulas
 ("F007 exchange symmetry (authors' units, it. 99)", 23, 57, 9.9, (7, 13), 57 / 117),
 ("F007 power law in some variable (it. 66-68)", 92, 120, 85.0, None, 1.0),
 ("F007 scaling beyond units (it. 99)", 39, 117, 30.5, (26, 35), 1.0),
]
wiki_null_sd = (53 - 44) / (2 * 1.96) / sqrt(66)       # Wikipedia power-law null [44, 53] at n = 66 (it. 91)
print("required size of a second source for 80% power (one-sided 2.5% gate)\n")
print(f"{'test':52s} {'effect':>14s} {'n same':>8s} {'n half':>8s} {'formulas same':>14s} {'formulas half':>14s}")
for name, k, n, m0, iv, share in tests:
    p1, p0 = k / n, m0 / n
    sd0 = ((iv[1] - iv[0]) / (2 * 1.96) / sqrt(n)) if iv else wiki_null_sd
    a = n_needed(p1, p0, sd0); b = n_needed(p0 + (p1 - p0) / 2, p0, sd0)
    print(f"{name:52s} {p1:6.1%} vs {p0:5.1%} {a:8d} {b:8d} {a / share:14.0f} {b / share:14.0f}")

print("\npower the Wikipedia run (66 parsed equations, iteration 91) had, if the Feynman effect sizes were true:")
p1, p0 = 92 / 120, 48.3 / 66
pw = binom_sf(54, 66, p1)                               # gate: above 53
print(f"  power-law share: Feynman rate {p1:.1%}; expected {66 * p1:.1f} of 66; gate 'above 53'; power = {pw:.2f}; observed 52")
print(f"    probability of an observation of 52 or more at the Feynman rate: {binom_sf(52, 66, p1):.2f}; at the null rate {p0:.1%}: {binom_sf(52, 66, p0):.2f}")
lam = 4 / 120 * 66
pois_sf = lambda k, l: 1 - sum(math.exp(-l) * l ** i / math.factorial(i) for i in range(k))
print(f"  exact limit links: Feynman rate 4 per 120 formulas -> {lam:.1f} expected in 66; gate 'above the null maximum 5'; power = {pois_sf(6, lam):.3f}; observed 5 (two true relations)")
print("\nlimit links (F006): formulas needed for 80% power, by the null maximum the source produces")
for c in (0, 2, 5):
    l = 0.1
    while pois_sf(c + 1, l) < 0.8: l += 0.01
    print(f"  null maximum {c}: needs {l:.1f} expected links = {l * 30:.0f} formulas at the Feynman rate (1 per 30)")
print("\npi census (F008): 41 nodes gave p = 0.0019 (z about 2.9); z grows as sqrt(nodes):")
for eff, lab in ((1.0, "same effect"), (0.5, "half effect")):
    need = 41 * ((1.96 + 0.84) / (2.9 * eff)) ** 2
    print(f"  {lab}: {need:.0f} pi nodes; at the Feynman density (41 nodes per 100 formulas) {need / 0.41:.0f} formulas; Wikipedia gave 1 node in 58 parsed")
print("\nshape-level transfer of shared pieces (F005, it. 54-55): 24 of 488 nodes saved on 20 outside formulas against a null of 1.8")
p1, p0 = 24 / 488, 1.8 / 488
for N in (10, 20, 50):
    n = round(N * 488 / 20); thr = n * p0 + 1.96 * sqrt(n * p0 * (1 - p0))
    print(f"  {N} formulas ({n} nodes): power {binom_sf(math.floor(thr) + 1, n, p1):.2f}; at half the effect {binom_sf(math.floor(thr) + 1, n, p0 + (p1 - p0) / 2):.2f}")
