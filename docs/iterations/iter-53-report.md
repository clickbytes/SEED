# Iteration 53 report (2026-12-06)

Plan: [`iter-53.md`](iter-53.md). Output: `experiments/2026-12-06-iter53/output-iter53.txt`. Probe 099. Data: Table VI of arXiv:1905.11481 read from its ar5iv rendering (the PMC copy of the table was behind a reCAPTCHA check and was not fetched); the 20 formulas are transcribed in `src/seed/feynman.py` (`BONUS`) by me.

| node | result | gate |
|---|---|---|
| 53A transcription, dimensions | 20 of 20 homogeneous (after fixing a parser bug for fractional exponents; before the fix 17 of 20) | at least 18: **pass** |
| 53B dictionary of the 100 applied to the 20 | 10 typed entries; nodes saved on the 488 nodes of the bonus formulas: **0**; null 0 | above the null: **not met** |
| 53C fresh dictionary on 120 | 860 bits (7.3%), null mean 79 [-43, 223]; the 100 alone: 874 bits (10.5%) | report: the 20 add nothing |

## Reading

- **The pieces do not transfer.** None of the ten pieces learned on the Feynman-Lectures formulas occurs in the 20 formulas drawn from Goldstein, Jackson, Weinberg and Schwartz (the Lorentz factor appears in the bonus formulas in another form, `sqrt(1 - v**2/c**2)` not its reciprocal, and the Planck factor does not appear at all). Adding the 20 to the corpus changes the total saving from 874 to 860 bits; they bring one new small piece (`v/c`).
- Consequence for F005: the repeated pieces are properties of a **book's vocabulary of laws** (relativity and thermal physics as presented by one author), not demonstrated as pieces shared across sources. The 20 bonus formulas are, by the authors' choice, more complex and mostly from other subjects (scattering, cosmology, celestial mechanics), so the test is stiff, and 20 formulas are few; the result is a failure of transfer in this one test, not proof that no transfer exists.
- F005 is narrowed to "within the Feynman-Lectures set, a dictionary of shared pieces compresses the laws far beyond a relabelling null"; the cross-source claim is not supported by this test (gate not met).
- The parser bug (fractional dimension exponents read as zero) made three Gaussian-unit equations look inhomogeneous; the homogeneity check caught it, which is its purpose.

## Next

```mermaid
graph TD
  I53([iter 53: no transfer to the 20 bonus equations]) --> I54[54 name-invariant, form-level pieces: 'one minus a squared ratio', 'a ratio inside a trigonometric function': does a coarser dictionary transfer?]
  I54 --> I55[55 layer 2: invariances]
```
