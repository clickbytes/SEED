# Iteration 66 report (2026-12-06)

Plan: [`iter-66.md`](iter-66.md). Output: `experiments/2026-12-06-iter66/output-iter66.txt`. Probe 109.

Of 120 formulas, 66 have two variables of the same assigned dimension. In 21 of them swapping a pair leaves the expression unchanged (checked numerically at three random points; a first version with `sympy.simplify` was too slow and was replaced before any result was seen). The null (each leaf redrawn among variables of the same dimension, 100 runs) gives mean 8.7, 95% interval [5, 14]. Gate: **met** (21 above 14).

Symmetric formulas include the Gaussian, `x1 x2`-type products (gravitation, Coulomb), distance between two points, and sums of like terms, 21 in all (list in the output).

## Reading

- Exchange symmetry of same-dimension variables is about 2.4 times what random leaf assignment gives: laws treat like quantities alike more than structure alone would. This is the plainest form of "symmetry" a formula shows, and is known (a force between two masses does not depend on which is called 1); the measurement is that it is a measurable property of the corpus.
- Caveats: the null is occurrence-level shuffling, which also breaks products such as `m1*m2` in ways that a gentler null (swap whole variables) would not; the dimension assignments are mine; the symmetry is of the formula, not of the underlying law (a symmetric formula could be written asymmetrically). Not a result about continuous symmetries or conservation laws; layer 3b is still mostly open.

## Next

```mermaid
graph TD
  I66([iter 66: exchange symmetry 21 vs null 8.7]) --> I67[67 gentler null: swap whole variables; check the result survives]
  I67 --> I68[68 scaling symmetry: formulas homogeneous under rescaling of one variable alone]
```
