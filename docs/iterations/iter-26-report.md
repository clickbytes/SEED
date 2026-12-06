# Iteration 26 report (2026-12-06)

Plan: [`iter-26.md`](iter-26.md). Output: `experiments/2026-12-06-iter26/output-iter26.txt`. Probe 074.

For each of the 26 analogy classes: the share of 2,000 label shuffles in which the class spans at most as many distinct domains as it does (small p = more concentrated in few domains than chance).

| p | class | members | domains |
|---:|---|---:|---:|
| 0.0005 | `y = C x^(1, 1)` (product of two quantities) | 20 | 4 |
| 0.0015 | `y = C x^(1, 2)` (a quantity times a square) | 11 | 3 |
| 0.0100 | `(1 - P)` (one minus a dimensionless ratio) | 11 | 4 |
| 0.0140 | `X (1 - P)^(-1/2)` (a Lorentz-factor shape) | 3 | 1 |
| 0.08 and above | the remaining 22 classes | | |

Prediction (at least 3 classes with p < 0.05): **confirmed** (4 of 26; 2 survive Bonferroni at 0.05/26: the two proportionality-type classes).

## Reading

- The concentration found in iteration 24 comes from a few classes (membership checked): the product class has 10 mechanics and 8 electromagnetism laws out of 20; the quantity-times-square class 7 mechanics and 3 electromagnetism out of 11; the `(1 - P)` class has 7 of its 11 members in relativity (a second class with the same label has 1 each in three domains); the Lorentz-factor shape is 3 of 3 in relativity. These reflect how the corpus was assembled (the textbook mechanics and electromagnetism laws dominate) and where the Lorentz factor lives. Nothing here points to a cross-domain structure.
- Classes spanning many domains (`y = C x^(1)` with 16 laws over 9 domains, `x^(-1, 1)` with 11 over 7) are the plain proportionality classes with p of 0.7 to 0.8, i.e. exactly what random labels would give; they are the least informative classes, as expected.
- Together with iteration 24: the corpus shows domain-specific templates, and the generic classes are generic. The analogy engine's useful output is the list of the *non-generic* classes, which is short and explained.

## Next

```mermaid
graph TD
  I26([iter 26]) --> P1[27P1 domain-balanced corpus: equal numbers per domain]
  I26 --> P2[28P2 the 22 non-concentrated classes: a human check that each has a known principle]
  I26 --> P3[29P3 primary sources for the flagged data files]
  I26 --> P4[30P4 owner decisions]
```
