# Iteration 113 report (2026-12-07): the universe-independent skeleton and the numbers that vary

Plan: [`iter-113.md`](iter-113.md) (data, constant list, measures and gate written before the run). Script and output: `experiments/2026-12-07-iter113/skeleton113.py`, `output-iter113.txt`. Probe 146. Data: the 100 Feynman and 20 bonus equations (third-party).

## Results

| measure | result | registered expectation | verdict |
|---|---|---|---|
| 1. reach of named universal constants | 69 of 120 formulas (57%) contain at least one; c in 29, epsilon in 22, h in 15, kb in 14, G in 7, hbar in 1; 51 formulas (43%) contain none; 15 contain two, 2 contain three | descriptive | n/a |
| 2. share of pi-formulas with no named constant | **6 of 39 (15%)** | at least 50% | **not met** |
| 3. pi with epsilon, el_ct, G, h, hbar (full list) | 32 of 43 (74%) against 7 of 77 (9%); one-sided Fisher p < 0.0001 | above chance | met |
| 3. control c, kb | 12 of 41 (29%) against 27 of 79 (34%); p = 0.77 | no association | met |
| 4. without epsilon and el_ct (G, h, hbar) | 19 of 23 (83%) against 20 of 97 (21%); p < 0.0001 | convention check | association stays |
| 4. secondary (post hoc readings) | electric constants only 68% against 24% (p = 0.0002); h and hbar only 15 of 16 (94%) against 23%; G only 4 of 7 (57%) against 31% (p = 0.15, n = 7) | reported | h carries nearly all of it |

**Gate (registered):** the lead is "supported" only if measure 2 holds and measure 3 is above chance for the full list and not for the control. Measure 3 holds, **measure 2 does not**, so the lead is **not supported in the registered form**: pi does not live apart from the physical constants; in these textbook laws 85% of the formulas with pi also contain epsilon, G, h, hbar, c or kb, and the association with the sphere and cycle constants is strong.

## What the data say, in the lead's own terms

1. **The skeleton exists and is large.** 51 of 120 formulas (43%) contain no named universal constant at all: their numbers are mathematical only (1, fractions, pi, roots) and the rest are variables. This agrees with iteration 19 (97% of the numerical factors of 102 unit-fixed laws are 1, simple fractions, pi or a square root).
2. **The physical numbers the laws name are few.** Six constants are used. Three of them (c, h, k_B) are fixed exactly by the 2019 SI definition, one (epsilon) is derived from alpha with them in the ledger, and G is the only one of the 28 independent inputs that appears directly. Quark masses, mixing angles, the Higgs scale and the cosmological term appear in none of these 120 formulas as named constants.
3. **pi travels with the constants that carry a convention.** pi is in 94% of the formulas containing h or hbar (the cycle: hbar = h / 2 pi) and in 68% of those containing epsilon (the sphere: 4 pi in Coulomb's law). Iteration 84 found that 11 of 14 formulas lose every pi when hbar is used; iteration 82 found that the sphere's 4 pi moves into epsilon and G when written differently. So most of this association is pi being placed by the choice of units, which is the statement that pi is not an input but a bookkeeping of geometry.
4. **The pi that is free of constants is the pure geometry.** The six formulas are the Gaussian (I.6.2, I.6.2a, I.6.2b: normalisation), the flux through a sphere (II.3.24: sphere), a current from a circulating charge (II.34.2a: cycle), and a wave number from a lattice (III.15.27: cycle). These are F008's three categories, with no physical constant in sight.
5. **pi does not enter the values of the inputs.** The numerology meter had pi as a leaf in every enumeration and found matches at the level of chance (F003, iteration 107), so nothing here supports pi as a source of the numerical values of the 28 numbers; what it does is appear in how constants are written (4 pi in epsilon, 2 pi in h).

## Analytic part (checked in the script)

The surface of the unit sphere in n dimensions, 2 pi^(n/2) / Gamma(n/2), equals 2 pi, 4 pi, 2 pi^2 and 8 pi^2 / 3 for n = 2, 3, 4, 5, so the power of pi is n/2. pi is the same number in every universe, and the power of pi in a geometric factor measures the dimension of space (iteration 105 used this on the corpus). In curved space the number pi does not change but the ratio circumference to radius does: 5.782 for curvature k = 1 and radius 0.7, against 6.283 flat. So the lead "pi is universal" is mathematics and holds; the lead "pi is where to start" holds in the sense that the geometry that pi encodes (sphere, cycle, Gaussian) is the skeleton, and it does not hold in the sense of pi being independent of the physical constants as they are written.

## Limits

Two third-party textbook sets (one author's choices); the constant list is mine and fixed before the run; the association with h and epsilon depends on the units (SI against Gaussian), as the convention check shows only partly; the secondary readings are post hoc and have small numbers; the claim about other universes is mathematics, not a measurement.
