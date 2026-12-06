# Iteration 99 report (2026-12-06)

Plan: [`iter-99.md`](iter-99.md). Output: `experiments/2026-12-06-iter99/output-iter99.txt`. Probe 135. Corpus: the 100 Feynman equations plus the dataset's own 20 bonus formulas (`BonusEquations.csv`); dimensions taken from the authors' `units.csv` by variable name, not from my assignments.

## Step 1: my bonus transcription against the dataset's (report only)

A first attempt compared rows in order, but my bonus set is in a different order, so it said 0 of 20 (discarded, noted in the script). By shape (variables erased) and variable count: **17 of 20** dataset formulas have a same-shape formula among mine. The three unmatched, read by hand: `test_13` (Jackson 3.45): the dataset has the SI form with `1/(4 pi epsilon)`, mine is in Gaussian units (declared in the data README); `test_20` (Klein-Nishina): the dataset writes `h^2` with a different `pi` bookkeeping, mathematically the same as my `pi hbar^2` after `h = 2 pi hbar`, the same cycle-pi as iteration 84; `test_10` (relativistic aberration): the shape key differs, not examined further, so I do not claim a transcription error or its absence for that one.

## Step 2: homogeneity

The dataset's 20 bonus formulas: **20 of 20 homogeneous** under the authors' units (all variables found in `units.csv`). Gate at least 95%: met.

## Step 3: the dimension-dependent tests with the authors' dimensions

| test | authors' dimensions | earlier (my dimensions) | gate |
|---|---|---|---|
| exchange symmetry (iteration 66) | 23 of 57 eligible; null mean 9.9, 95% [7, 13] | 21 vs 8.7 [5, 14] | above 97.5th percentile: **met** |
| scaling symmetry beyond units (iteration 79) | 39 of 117 with extra >= 1; null mean 30.5, 95% [26, 35] | 40 vs 31.2 [27, 35] | **met** (39 above 35) |
| pi census (iteration 81, Feynman and bonus only) | 41 nodes: G 12, C 8, N 3, P2 3, O 15; classified 56%; chi-square 20.8, permutation p = 0.0019 (n = 35) | 35 of 69 = 51%, p < 0.0001 (own corpus included) | share at least 51% and p < 0.025: **met** |

## Reading

- With dimensions that are not mine, three formula-level results survive with the same direction and similar margins: exchange symmetry (23 vs about 10), scaling beyond units (39 vs 30), and the sphere/cycle/normalisation classification of pi (56%, p = 0.0019). This answers the objection recorded in the findings, "dimension assignments are mine", for the Feynman and bonus corpora. It does **not** answer the other objection: the equations are the same textbook-family set, and the unit file is a third-party copy of the original release.
- The pi census is weaker than in iteration 81 (p = 0.0019 against p < 0.0001) because the own corpus (28 more nodes) is not in this run. F001's unit-fixed share with the authors' dimensions was not recomputed here.
- The earlier external results on Wikipedia equations stay as they were: not confirmed there (iteration 91 after the erratum); that set had no usable dimensions, so those tests are still open on a second equation set.

## Next

```mermaid
graph TD
  I99([iter 99: authors' units: F007 and F008 hold on Feynman+bonus]) --> I100[100 F001 with authors' dimensions against the vocabulary null: is the 26% unit-fixed share the same?]
  I100 --> I101[101 F005 with the authors' dimension typing: dimension-typed pieces]
```
