# Iteration 85 report (2026-12-06)

Plan: [`iter-85.md`](iter-85.md). Output: `experiments/2026-12-06-iter85/output-iter85.txt`. Probe 125.

| set | formulas | per-formula rank (0, 1, 2, 3, 4, 5) | use current I | use temperature Th | global rank |
|---|---:|---|---:|---:|---:|
| SI (Feynman) | 100 | 8, 10, 33, 33, 15, 1 | 44 | 15 | 5 |
| Gaussian-class (bonus) | 20 | 1, 2, 4, 13, 0, 0 | 2 | 0 | 4 |

Amount of substance (N) is not used in either set.

## Reading

- **Prediction partly violated.** I predicted 0 bonus formulas with I, Th or N exponents. Two bonus formulas use SI-named classes (charge, potential, vector potential, permittivity: the entries from the Weinberg or Goldstein-type lines that were assigned SI classes), so the bonus set is mixed and its global rank is 4, not 3. I did not recompute the rank of only the Gaussian-class formulas.
- In SI, 44% of the formulas need the current as an independent dimension and 15% need temperature; no formula in either set needs more than 5 independent dimensions and 89 of 120 formulas need 3 or fewer (all but 29: 15 + 1 + 13 in the 4 and 5 classes... counted from the table: ranks 0-3 are 8+10+33+33+1+2+4+13 = 104; ranks 4-5 are 16). So 104 of 120 formulas (87%) need at most mechanics' three dimensions (M, L, T).
- Lead 2's practical answer: electric current and temperature are the only extra dimensions the corpus uses, in about half of the SI formulas; in Gaussian conventions the current disappears (13 of 20 formulas of rank exactly 3, only 2 use I). Whether there is "one dimension less" in nature depends on the convention, and the data cannot say more.

## Next

```mermaid
graph TD
  I85([iter 85: M, L, T cover 87%; I and Th are the extras]) --> I86[86 synthesis: units, cycles, geometry, normalisation together; remaining numbers; F008]
```
