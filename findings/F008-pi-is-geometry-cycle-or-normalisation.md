# F008: the pi in formulas is a sphere or circle, a cycle, or a Gaussian normalisation

**Status:** finding (2026-12-06). Sources: probes 120, 121, 122, 124; iterations 80, 81, 82, 84.

## Statement

In the 120 Feynman and bonus formulas and the 166 own equations, the 69 product nodes containing pi are explained by rules written before the run in 51% of cases (20 geometric with a length: `4 pi r^2`, `2 pi r`, `pi r^2`, `4 pi r^3 / 3`; 8 cycles: `2 pi` with time, frequency or h; 7 Gaussian normalisations). The pi coefficient is tied to its companion: `4` goes with a squared length 11 times and `2` never; `2` goes with time-like quantities 8 times (chi-square 29.6, permutation p < 0.0001). In formulas with Planck's constant, writing `h = 2 pi hbar` removes every pi from 11 of 14 formulas; the 3 that keep a pi are geometric (Bohr radius), mode density (Planck) and Gaussian (thermal wavelength); formulas written in frequency or wavelength gain one (6): the cycle pi follows the convention (h with nu, hbar with omega). In a registered table test on 20 monomials, 13 match against a null of 4.8 [2, 8].

## Partial support for an n-dimensional geometric reading (not a test)

The table holds both the 3-sphere area (`4 pi r^2`) and the circle (`2 pi r`, line sources); both occur. The sphere's `4 pi` sits in the point law in SI electromagnetism (`epsilon`) and in the field equations of gravity (`G`): whether it is written in one place or the other is a convention for the constant (iteration 82: Newton's G is already the unrationalised form).

## Caveats

- Known physics (Gauss's law, angular frequency, Gaussian integrals); the measurement is that the rules written first explain half of the nodes and tie coefficients to companions.
- The remaining 28 nodes were read after the run; 19 contain `epsilon` or `G` with a multiple of 4 pi; that reading is post hoc and was corrected for G (iteration 82).
- Small samples (20 monomials in the table test, 69 nodes); the tables are mine; both corpora are textbook-family.

## External check (iteration 91 and 94)

**Untestable:** the mechanical parse of the Wikipedia equation lists leaves no pi nodes among the 66 equations that survive its filters, and the external dimension map (114 symbols) annotates 2 equations. F008 has not been tested outside the project's corpora.

## Check with the authors' units (iteration 99)

On the Feynman and bonus formulas with dimensions from `units.csv`: 41 pi nodes, 56% explained by the registered rules (geometric 12, cycle 8, normalisation 3), coefficient-companion permutation p = 0.0019. Holds with units that are not mine; still not tested on a second equation set.

## Dimension of space (iteration 105)

The geometric class is, more exactly, the geometry of three-dimensional space. Exact n-dimensional forms: the sphere factor 4 pi becomes 2 pi^(n/2)/Gamma(n/2); sqrt(pi) in the Maxwell distribution exists only for odd n; pi^2/15 in the black-body law exists only because n + 1 is even (zeta(4) = pi^4/90). In the 120 Feynman and bonus formulas, 12 of the 15 template-fitting pi nodes fit n = 3 (sphere) or n = 2 (circle), against a permutation null of 4.6 (p < 0.0001); the other 3 are one-variable Gaussians; none needs n >= 4.

## What would withdraw it

A second independent corpus where the coefficient-companion association is absent, or where the rules explain well below 51%.

## Iteration 113: where pi travels (2026-12-07)

On the 100 Feynman and 20 bonus formulas (third-party), pi is far more frequent in formulas containing epsilon, G, h or hbar (74%) than in those without (9%; one-sided Fisher p < 0.0001), and not associated with c or k_B (p = 0.77). It sits in 94% of the formulas with h or hbar and in 68% of those with epsilon, which is where the unit system places the cycle's 2 pi and the sphere's 4 pi; the pi that has no named constant (6 of 39 formulas) is the Gaussian normalisation, the flux through a sphere and cycle quantities, the same three categories as above. The registered expectation that most pi-formulas are free of constants (at least 50%) was **not met** (15%). Caveats: one author's laws, my constant list, SI conventions. See [`iter-113-report.md`](../docs/iterations/iter-113-report.md).

## Statistics (iteration 130)

Coefficient of pi against its companion, authors' units, 100,000 permutations instead of 10,000: chi-square 20.8 on 35 nodes, 115 permutations at or above, p = 0.0012 (other seeds 0.0011 to 0.0013). Passes a Bonferroni correction over the 21 gated tests, not one over all 169 probes (0.0003). The association of pi with epsilon, G and h (Fisher exact, p < 0.0001) passes both.
