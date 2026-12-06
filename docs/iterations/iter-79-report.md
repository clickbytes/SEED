# Iteration 79 report (2026-12-06)

Plan: [`iter-79.md`](iter-79.md). Output: `experiments/2026-12-06-iter79/output-iter79.txt`. Probe 119. Corpus: 120 Feynman and bonus formulas (118 evaluated; 2 had no valid sample points). A first run crashed on a shuffled formula containing complex infinity; a guard was added and the script rerun, no change to the design.

Question (the owner's suggestion, in a measurable form): how many independent scaling symmetries does a formula have beyond the unit rescalings every dimensionally consistent formula has?

| | real | null (occurrence redraw within dimension, 100 runs) |
|---|---:|---|
| formulas with at least one extra scaling symmetry | 40 of 118 | mean 31.2, 95% [27, 35] |
| mean extra symmetries per formula | 0.45 | 0.35 [0.29, 0.40] |

Distribution of extra symmetries in the real set: 0 (78), 1 (31), 2 (6), 3 (2), 4 (1). Gate (above the null's 97.5th percentile): **met** (40 above 35).

Of the 40, 20 are pure monomials (products of powers, where extra symmetries are guaranteed by the form) and 20 are not: Gaussians (`I.6.2`: scaling theta and sigma together), the Planck-type and Boltzmann-type formulas (`E/kT`-type arguments: scaling E and kT together is a symmetry of the argument), `I.11.19` (4: a sum of products, homogeneous in several groups at once), and others.

## Reading

- An extra symmetry beyond units is what a physicist would call a hidden scaling of the law: only the *ratio* of two quantities matters (a regime parameter: energy over kT, width over scale). 20 non-monomial formulas have it, about 17% of the corpus. This is the same object as the regime parameters of iteration 62, now seen as a symmetry group; consistent with it, not independent of it.
- The excess over the null is modest (40 vs 31) and the null is a redraw that keeps units but breaks forms. The claim stays small: laws are more often "functions of fewer combinations than their units allow" than same-dimension reshuffles of their own leaves; nothing here is new to physics.
- This is as close as formulas get to the owner's idea: the relevant symmetry is of the *law* (a group acting on its variables), and what a formula can show is only scalings. Rotations, translations and gauge symmetries need the Lagrangian level (iterations 70-72), where the data bottleneck is the missing independent corpus.

## Next

```mermaid
graph TD
  I79([iter 79: 20 non-monomial formulas have an extra scaling symmetry, 40 vs null 31]) --> I80[80 replicate on the own corpus with registry dimensions]
  I80 --> I81[81 which regime parameters: compare the extra-symmetry directions with the dimensionless groups of iteration 62]
```
