# Iteration 7 report (2026-12-06)

Plan: [`iter-07.md`](iter-07.md). Output: `experiments/2026-12-06-iter7/output-iter7.txt`. Probes 044-046.

| Node | Result | Gate |
|---|---|---|
| 7T1 Slater magnitudes, as registered | Spearman 0.688, median relative error 308%, worst 1216% (Cu); sign accuracy 83% (equal to the iter-6 rule) | **fail** |
| 7T1 amended | the registered "outermost = max n + 0.8 l" picked 3d for Cu instead of 4s, a mistake in the plan. Amended to "highest n, then highest l": Spearman 0.851, median relative error 99%, sign accuracy 79% | **fail** (the amended variant is post hoc and still fails) |
| 7T2 pooled signs, k = 1..6 | 268 transitions, 79%; baseline 95th percentile 63%; by k: 83, 79, 78, 78, 76, 76% | **fail** by 1 point against the 80% gate; far above chance |
| 7T3 exceptions | of 8 Madelung exceptions up to Z = 54, five move to a half-filled or filled d (Cr, Mo, Cu, Pd, Ag); three (Nb, Ru, Rh) reach neither | reported |

## Reading

- **Magnitudes are not predicted.** Slater's rules were designed for orbital exponents, not as ionisation-energy predictors, and a squared effective charge amplifies every screening error (Ne is off by a factor of five). The honest finding is that the sign rule has content (79% over 268 transitions against 59% by chance, stable across k) and the magnitude model built on the same configurations does not.
- **The sign rule's pooled accuracy decreases slowly with k** (83% to 76%), consistent with the operator describing filling order while ignoring the energy shifts from stronger ionic charge.
- **Exceptions.** A stabilisation of half-filled and filled d subshells accounts for five of the eight exceptions; Nb, Ru and Rh do not fit it. This is a description of eight cases, not a model.
- Process note: a plan error (7T1's rule for the outermost electron) was found only because the numbers were absurd. Future plans get a smoke check of the rule on three known atoms before a run is registered.

## Next

```mermaid
graph TD
  I7([iter 7 done]) --> U1[8U1 smoke-check template for every future plan]
  I7 --> U2[8U2 the sign rule as a classifier: build a 4-line exceptions list and test on Z = 55..86 with sourced data]
  I7 --> U3[8U3 return to the instrument: recall curve of the single-number meter]
  I7 --> U4[8U4 F-boxes: anthropic null, Dirac numbers, MDL of the corpus]
  U2 --> G{>= 80% on Z = 55..86, above chance}
  U3 --> R8[iteration 8 report, PR]
  U4 --> R8
  G --> R8
```
