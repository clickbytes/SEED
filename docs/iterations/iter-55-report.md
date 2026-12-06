# Iteration 55 report (2026-12-06)

Plan: [`iter-55.md`](iter-55.md). Output: `experiments/2026-12-06-iter55/output-iter55.txt`. Probe 101.

The 19 shape-level pieces learned on the 100 Feynman formulas (iteration 54), applied unchanged to the repository's own corpus (right-hand sides):

| set | formulas | nodes | nodes saved | shuffled null mean, 95% interval |
|---|---:|---:|---:|---|
| whole own corpus | 166 | 1,326 | 190 | 68.7 [52, 94] |
| held-out half (frozen split, 53 equations) | 53 | 396 | 49 | 28.0 [17, 38] |

Gate (held-out half above the null's 97.5th percentile): **met** (49 against 38).

Pieces that occur in the own corpus (whole): a ratio of two quantities times a quantity (14 formulas), `1/2 S^2 S` (8; the kinetic / spring / capacitor quadratic-energy shape), a product of three quantities (7), the **Lorentz-factor shape** `(1 - S^2/S^2)^(-1/2)` (5), and three singletons. In the held-out half only the first three kinds occur (4, 3, 4 occurrences); the Lorentz shape occurs only in the other half.

## Reading

- A dictionary learned on one source transfers to a second source, beyond a null, including in data never used to tune anything, and the transferred pieces include two with a physical shape: the quadratic-energy form `1/2 * S * S^2` and the Lorentz-factor form. This is stronger than the bonus-equation result of iterations 53-54, where only algebraic idioms transferred, and supports reading F005 as "laws are built from a small set of recurring forms", with the caveat below.
- Margins are small in the held-out half (49 against 28 nodes: a gain of 21 nodes on 396), and only three kinds of piece occur there, two of them generic. The physics-shaped pieces show up with certainty only in the whole corpus.
- Caveat on independence: the own corpus was written by the analyst from standard textbooks, which are the same family of sources as the Feynman Lectures; the transfer is within "textbook physics", not across kinds of sources. The bonus formulas are the only case from other books, and there the physics-shaped pieces did not occur.

## Next

```mermaid
graph TD
  I55([iter 55: transfer to own corpus, incl. held-out]) --> I56[56 consolidation: F005 text, findings README, summary]
  I56 --> I57[57 layer 2: exchange symmetry and scaling rank of the formulas, with a null]
```
