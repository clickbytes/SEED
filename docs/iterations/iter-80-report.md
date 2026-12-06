# Iteration 80 report (2026-12-06)

Plan: [`iter-80.md`](iter-80.md). Output: `experiments/2026-12-06-iter80/output-iter80.txt`. Probe 120. Corpus: 120 Feynman and bonus formulas plus 166 own equations; 20 eligible monomials with `pi^(+-1)` and exactly one length-dimension variable (11 from Feynman, 9 from own).

| reading | matches | null (permuting length exponents, 10,000 runs) | above the 97.5th percentile |
|---|---:|---|---|
| (a) registered table: (2, 1), (1, 2), (4, 2), (4/3, 3) | 13 of 20 | 4.8 [2, 8] | **yes** |
| (b) post hoc, table plus (4, 1) (potential of a point source) | 15 of 20 | 8.0 [5, 11] | yes |

Gate (registered reading (a)): **met**.

## What matches and what does not

Matches: the inverse-square laws with `4 pi r^2` (Coulomb, point charge field, spherical intensity, flux, stellar luminosity), `2 pi r` (wire field, magnetic field of a moving charge), the circle area `pi R^2` (geometric cross-section), `4 pi d^2` (III.13.18).
Misses (7): the Coulomb potential and energy (`4 pi r`, the integral of the area law; added in reading (b)), `2 pi alpha/(d n)` (a diffraction-type formula where `2 pi` is an angle), the pendulum period `2 pi sqrt(l/g)` (`2 pi` is a full cycle, with `sqrt(l)`), Stokes drag `6 pi R eta v` (the 6 comes from the hydrodynamic solution, not from a simple surface), `3 q^2/(20 pi d epsilon)` and `3 G M^2/(8 pi R^4)` (integrated energy of a sphere).

## Reading

- The prefactors of pi that go with a length are geometric in the sense the owner suggests: 13 of 20 follow the surface/circle/volume table written beforehand, against about 5 for a permutation of the length exponents. The unexplained 7 are all one of two kinds (integrals of a geometric law, or a full-cycle `2 pi` of a period); they are not random.
- Caution: 20 formulas; the table is mine and is textbook; the null permutes exponents among formulas of the same corpus, which keeps the pi coefficients. The fact that physical laws are geometric (flux through spheres, circles) is known; the measurement is only that a registered geometric table explains most of the cases.
- Together with iteration 62 (regime parameters), 79 (hidden scalings) and the earlier count (about 90% of pi atoms are geometric), the structure so far is: **geometry (sphere, circle) fixes the pi and the power of the length; dimensional analysis fixes the units; a few regime parameters (v/c, E/kT) fix the forms**. Whether a deeper object lies under these three is not testable on formulas.

## Next

```mermaid
graph TD
  I80([iter 80: geometric pi-table 13 of 20 vs null 4.8]) --> I81[81 the same for the integrals: ratio of exponents between a law and its potential or energy (r^-2 to r^-1) as derivative pairs]
  I81 --> I82[82 spatial dimension: do the exponent patterns change if the corpus is restricted to 2D and 1D systems (line charge, plane)]
```
