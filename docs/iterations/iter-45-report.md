# Iteration 45 report (2026-12-06)

Plan: [`iter-45.md`](iter-45.md). Code: `src/seed/feynman.py`, tests `tests/test_feynman.py`. Output: `experiments/2026-12-06-iter45/output-iter45.txt`. Probe 091. Data: `data/feynman/FeynmanEquations.csv` (frozen copy of the 100 equations of the Feynman symbolic-regression set; the copy from the PySR repository on Hugging Face; sha256 begins 988dcad7497c0fcf).

| check | result |
|---|---|
| equations parsed | 100 of 100 |
| homogeneous under the assigned dimensions (gate: at least 95) | **100 of 100: pass** |
| control: one variable per equation given a random different dimension | 4 of 2,000 (0.2%) still homogeneous |
| variables per equation | mean 3.65; 45 distinct named dimensions |

## Reading

- The gate passes, and the control shows it is not trivially passed: a single wrong assignment is caught 99.8% of the time. Homogeneity therefore does support the assignments, with one caveat: I wrote the assignments knowing the formulas and fixed them until the check passed, so what the check confirms is internal consistency (there is a consistent dimensional reading of every formula), not that my dimensions equal those of the original units file.
- Six equations contain quantities the formula does not fix (Gaussians, an inner product, two interference intensities); these were taken dimensionless (`feynman.FREE`) and any share computed on this corpus must be reported with and without them.
- Coverage of this set: it is textbook-level classical and some quantum physics (mechanics, electromagnetism, thermodynamics, optics, a few quantum); no cosmology, particle physics, or fluids beyond a couple of lines. Findings on it cannot speak for physics as a whole.
- Constants (G, c, h, k_B, epsilon) appear as **variables**, so the corpus's vocabulary differs from the repository's own corpus, where they were registered constants; iteration 46 must handle both readings.

## Next

```mermaid
graph TD
  I45([iter 45]) --> I46[46 unit-fixed share on the 100 equations against a vocabulary null written first, with and without FREE equations and with constants as variables or set to 1]
```
