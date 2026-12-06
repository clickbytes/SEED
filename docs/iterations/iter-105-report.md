# Iteration 105 report (2026-12-06)

Plan: [`iter-105.md`](iter-105.md). Output: `experiments/2026-12-06-iter105/output-iter105.txt`. Probe 140.

## 1. Familiar pi factors in n dimensions (symbolic, exact)

| n | sphere surface S_(n-1) | ball volume V_n | Gauss-law potential (n-2) S_(n-1) | Maxwell speed factor | black-body energy density |
|---|---|---|---|---|---|
| 1 | 2 | 2 | (none) | sqrt(2)/sqrt(pi) | (no transverse photons) |
| 2 | 2 pi | pi | 0: the potential is logarithmic | 1 | zeta(3)/pi: not a power of pi |
| **3** | **4 pi** | **4/3 pi** | **4 pi** | **sqrt(2)/sqrt(pi)** | **pi^2/15** |
| 4 | 2 pi^2 | pi^2/2 | 4 pi^2 | 1/2 | 9 zeta(5)/pi^2 |
| 5 | 8/3 pi^2 | 8/15 pi^2 | 8 pi^2 | sqrt(2)/(3 sqrt(pi)) | 8/189 pi^3 |
| 6 | pi^3 | pi^3/6 | 4 pi^3 | 1/8 | 225 zeta(7)/(4 pi^3) |

Three facts follow, each exact:
- **4 pi** in Coulomb's and Newton's laws is the surface of the unit sphere in three dimensions; in n dimensions it would be 2 pi^(n/2)/Gamma(n/2), with pi^2 at n = 4 and 5.
- **sqrt(pi)** in the Maxwell distribution appears only for odd n (Gamma of a half-integer); in even n the factor has no pi at all.
- **pi^2/15** in the black-body law (and the pi^4 in Stefan-Boltzmann's constant written with h) exists because n + 1 = 4 is even, so that zeta(4) = pi^4/90; in even n the same law carries zeta(3), zeta(5), zeta(7), which are not known to be rational multiples of powers of pi.

So the pattern of pi in physical formulas is a fingerprint of three-dimensional space: the power of pi and the presence of a square root of pi are set by n.

## 2. Corpus test (registered rules)

41 pi nodes in the 120 Feynman and bonus formulas: 15 fit a template, 8 are cycles (2 pi with a time or frequency, no length), 18 fit none. Of the 15: n = 3 for 10 (Coulomb, point source intensity, dipole fields, Lienard-Wiechert), n = 2 for 2 (field of a line current, a circular orbit), n = 1 for 3.

- Gate (nodes fitting at n = 2 or 3 above the permuted-coefficient null): **met**, 12 against null mean 4.6, 97.5th percentile 8, p < 0.0001.
- The three n = 1 nodes count against the hypothesis as written; they are the three Gaussian distributions of one variable (I.6.2, I.6.2a, I.6.2b), where the "dimension" is the number of variables of the distribution, not of space. The registered rule did not separate the two; I report them as against.
- One false positive: III.13.18 (`4 pi E d^2 k / h`) fits the n = 3 sphere template, but its 4 pi is 2 x 2 pi from writing hbar as h/(2 pi), not a sphere.
- An omission: the photon mode density (n-1) S_(n-1)/(2 pi)^n was listed in the plan but left out of the matching; with it Planck's law I.41.16 would fit at n = 3.

## 3. Post hoc reading (b), written after seeing the unfit nodes

h replaced by 2 pi hbar, and S_(n-1) (or 2 S_(n-1)) allowed next to epsilon or G, as in Gauss's law. Then 41 pi nodes become 29 (12 were cycles hidden in h, as in iteration 84), and 15 fit a template at n = 2 or 3, 3 at n = 1 (the same Gaussians), 2 remain cycles, 9 fit none. The 9 read by hand: Larmor's 1/(6 pi) = (2/3)/(4 pi), the uniform-sphere self-energy 3/(20 pi) = (3/5)/(4 pi), the dipole field with r^5, the hydrogen energy with (4 pi epsilon)^2, the Friedmann 8 pi G/3, and Planck's 1/pi^2 (three-dimensional mode density) are all three-dimensional factors multiplied by a further rational or by a square; II.24.17 (pi^2/d^2, standing waves) and III.15.27 (2 pi/d, a lattice wave number) are cycles in space. No node needed n = 4 or more. This reading was not registered and is not a test.

## Conclusion

Within this corpus, every pi that has a spatial meaning is the pi of a circle or of a three-dimensional sphere, and the exact n-dimensional formulas show that the power of pi, the square root of pi and the pi^2/15 would all change if space had another number of dimensions. This adds to F008 the dimension of space as the origin of its geometric class. It is known physics (the n-dimensional forms of Gauss's law and of Planck's law are textbook material); the count in this corpus is new.
