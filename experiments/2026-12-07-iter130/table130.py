"""Iteration 130, part B: one table of the gated tests with corrections for their number.

Plan: docs/iterations/iter-130.md. The rows and the rule for each p-value were fixed in the plan.
kind: 'p' a p-value printed in the log or computed in part A; 'bound' an upper bound from the design of the null.
"""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
N_PROBES = 169


def part_a(name: str, label: str) -> float:
    text = (HERE / f"output-null130-{name}.txt").read_text(encoding="utf-8")
    block = text[text.index(label):] if label else text
    return float(re.search(r"p = ([0-9.]+)", block).group(1))


ROWS = [
    # probe, finding or claim, test, p, kind, how the value was obtained
    ("088", "F001 (withdrawn later)", "determinacy contrast, physics against other fields", 1.4e-5, "p", "hypergeometric, printed"),
    ("093", "F005", "compression ratio against two relabelling nulls", 1 / 201, "bound", "z = +18 and +14 on 200 relabellings"),
    ("094", "F005", "dictionary saving in bits, 100 formulas", 1 / 101, "bound", "826 bits against a null of 4 on 100 runs"),
    ("095", "F005", "dictionary on template-independent subsets", 1 / 101, "bound", "355 bits against a null of 8 on 100 runs"),
    ("100a", "F005", "shape-level dictionary", 1 / 101, "bound", "261 nodes against 107 on 100 runs"),
    ("100b", "F005", "shape-level transfer to the 20 bonus formulas", 1 / 101, "bound", "24 nodes against 1.8 on 100 runs"),
    ("101", "F005", "shape-level pieces on the held-out part of the own corpus", 0.025, "bound", "49 against a 97.5th percentile of 38 on 100 runs"),
    ("108", "F005", "leave-family-out", 0.025, "bound", "above the 97.5th percentile at every step, 60 runs per step"),
    ("111", "F007", "power law in some variable", 0.025, "bound", "92 against a 97.5th percentile of 90 on 100 runs"),
    ("120", "F008", "geometric table for the coefficient of pi", 0.025, "bound", "13 against a 97.5th percentile of 8; no p-value printed"),
    ("121", "F008", "census of pi nodes, coefficient against companion, 286 formulas", 1e-4, "bound", "printed as p < 0.0001 on 10,000 permutations"),
    ("140", "F008", "n-dimensional templates", 1e-4, "bound", "printed as p < 0.0001 on 10,000 permutations"),
    ("146", "F008", "pi with epsilon, G, h against formulas without them", 1e-4, "bound", "Fisher exact, printed as p < 0.0001"),
    ("106", "F006 (not replicated)", "exact limit links, first source", part_a("f006", ""), "p", "part A, 1,000 relabellings"),
    ("135a", "F007", "exchange symmetry, authors' units", part_a("f007", "exchange symmetry:"), "p", "part A, 1,000 draws"),
    ("135b", "F007", "scaling beyond units, authors' units", part_a("f007", "scaling beyond units:"), "p", "part A, 1,000 draws"),
    ("135c", "F008", "coefficient against companion, authors' units", part_a("f008", ""), "p", "part A, 100,000 permutations"),
    ("150", "H-conic (iteration 117)", "pi in boost-type formulas", 0.036, "p", "Fisher exact, printed"),
    ("151", "operator dimension (iteration 118)", "the two relevant parameters rank first", 0.0020, "p", "exact rank-sum, printed"),
    ("152", "Koide (iteration 119, post hoc)", "look-elsewhere over 84 triples", 0.0014, "p", "20,000 random sets, printed as 0.14%"),
    ("155", "F005, second source", "shape-level transfer to the QUDT definitions", 1 / 101, "bound", "322 nodes against a 97.5th percentile of 119 on 100 shuffles"),
]

m = len(ROWS)
order = sorted(range(m), key=lambda i: ROWS[i][3])
bh_ok = [False] * m
kmax = 0
for rank, i in enumerate(order, 1):
    if ROWS[i][3] <= 0.05 * rank / m:
        kmax = rank
for rank, i in enumerate(order, 1):
    bh_ok[i] = rank <= kmax

print(f"rows {m}; Benjamini-Hochberg at 0.05 (largest passing rank {kmax}); Bonferroni over the table 0.05/{m} = {0.05 / m:.4f}; over the log 0.05/{N_PROBES} = {0.05 / N_PROBES:.5f}")
print("probe | claim | test | p or bound | kind | BH | Bonf. table | Bonf. log | source of the value")
for i, (pid, claim, test, p, kind, how) in enumerate(ROWS):
    print(f"{pid} | {claim} | {test} | {p:.2g} | {kind} | {'pass' if bh_ok[i] else 'fail'} | {'pass' if p <= 0.05 / m else 'fail'} | {'pass' if p <= 0.05 / N_PROBES else 'fail'} | {how}")
print()
print(f"pass Benjamini-Hochberg: {sum(bh_ok)} of {m}")
print(f"pass Bonferroni over the table: {sum(1 for r in ROWS if r[3] <= 0.05 / m)} of {m}; of these with a p-value (not a bound): {sum(1 for r in ROWS if r[3] <= 0.05 / m and r[4] == 'p')}")
print(f"pass Bonferroni over the log: {sum(1 for r in ROWS if r[3] <= 0.05 / N_PROBES)} of {m}")
print("rows that are bounds set by the size of the null (cannot pass a stricter threshold whatever the data): " + ", ".join(r[0] for r in ROWS if r[4] == "bound" and r[3] > 0.05 / m))
