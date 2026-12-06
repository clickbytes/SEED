# Iteration 74 report (2026-12-06)

Plan: [`iter-74.md`](iter-74.md). Output: `experiments/2026-12-06-iter74/output-iter74.txt`. Probe 115. Corpus: the own 166 equations, dimensions from the symbol registry.

| property | real | null mean, 95% interval | above 97.5th |
|---|---:|---|---|
| exchange symmetry (7 of 30 eligible formulas) | 7 | 3.0 [0, 5] | yes |
| formulas that are a power law in one variable | 150 of 166 | 145.1 [140, 148] | yes |
| (formula, variable) power-law pairs | 371 | 359.7 [351, 367] | yes |

Exponents: 1 (204), -1 (63), 2 (36), -1/2 (19), -2 (17), 1/2 (15), 4 (5), 3 (3): 320 of 371 (86%) in {1, -1, 2, -2}; half-integers are more frequent than in the Feynman set (34 of 371, 9%, against 4 of 223).

Gates: **met** for all three. F007 replicates on a second set of formulas, with the same small margins (power-law count 150 vs 145) and a strong null. Eligible formulas are only 30 of 166, because the registry's strict dimensions leave few same-dimension pairs, so the exchange result rests on 7 formulas. The corpus is written by the project, so this is a replication, not independence.

## Next

```mermaid
graph TD
  I74([iter 74: F007 replicates on own corpus]) --> I75[75 update F007 and summary; same method on the 20 bonus formulas alone as a small third set]
  I75 --> I76[76 symmetry-compression measure]
```
