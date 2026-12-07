# Iteration 127 report (2026-12-07): the seed as a one-parameter slice

Plan: [`iter-127.md`](iter-127.md), committed before the computation (commit 675b150). Script and output: `experiments/2026-12-07-iter127/line127.py`, `output-line127.txt`. Probes 163 and 164. Bookkeeping of two published conditions along chosen lines, not a finding; nothing enters `findings/`.

## Gates

| gate | result |
|---|---|
| L-G1 single-axis alpha limits of iteration 125 reproduced | **met**: x 2.009 (M1, registered 2.01) and x 1.901 (M2, registered 1.90) |
| L-G2 along D1 the physical point lies inside the combined window | **met** for both models and both deuteron thresholds |
| L-G3 intervals printed for every direction with percentiles of the edges | done |

## Result

Direction D1 (all fermion masses move together with the Higgs vev; alpha and Lambda fixed), s = ln of the multiplier of the vev:

| model | hydrogen stable | deuteron bound (z* = 2.38 / 2.73) | combined |
|---|---|---|---|
| M1 Borsanyi central | s > -0.69 (vev x 0.50) | s < +0.87 / +1.00 (x 2.4 / 2.7) | -0.69 to +0.87 / +1.00 |
| M2 anchored to the measured splitting | s > -0.64 (x 0.53) | the same | -0.64 to +0.87 / +1.00 |

The lower edge moves from -0.90 to -0.49 (16th to 84th percentile of the draws, M1) and from -0.88 to -0.40 (M2). The upper edge is set by the deuteron threshold alone and carries no error from the draws, because the error of the threshold itself (+-0.29, +-0.31 in z) was not propagated; the two schemes differ by 0.13 in s. The observed universe (s = 0) is inside the window in 100% (M1) and 99% (M2) of the draws, in the middle of the window, not at an edge.

Other directions (hydrogen only where the deuteron does not move): alpha only, hydrogen lost above s = +0.70 (M1) or +0.64 (M2), that is alpha x 2.0 or 1.9; electron mass only, lost above s = +1.09 (m_e x 3.0, M1) or +0.93 (x 2.5, M2); quark-mass difference only, lost below s = -0.51 (x 0.60) or -0.44 (x 0.64) and stable for every larger value; light quarks with m_e fixed (D3), window -0.51 to +0.87 (M1) or -0.44 to +0.87 (M2). The proton itself is stable inside every window above.

Along these lines the conditions reduce to **an interval in one number s**, and its width is about 1.6 in ln (a factor 4.5 to 5 in the vev). This is a statement about the chosen line.

## Answer to the owner's question

The seed is not one number or one function in general. Which direction (a, b, c, d) is a choice, and iteration 123 found rank 14 for 22 observables, so a single number describes a slice. For a physically motivated direction, the vev of the Higgs field, the conditions for hydrogen and deuterium do reduce to one interval. Varying the QCD scale at fixed vev and alpha is the same line with s replaced by -s, not a separate one. Alpha tied to the QCD scale through unification is not included (it needs a coefficient and a unification model not read from a source).

## Correction (iteration 129)

The papers below were read in iteration 129 ([`iter-129-report.md`](iter-129-report.md)). Two things change the reading of the table above. (1) The upper edge "deuteron bound" (2.4 to 2.7) is not the first condition that fails for the deuteron: its weak decay d -> p p e nu opens between 1.3 and 1.9 times the vev in models M1 and M2 (post hoc; Agrawal et al. give 1.2 to 1.4). (2) Damour and Donoghue find that heavy nuclei unbind at 1.36 +- 0.14, so the published upper edges disagree by a factor of two. The lower edge stands: 0.39 in Damour and Donoghue is the same condition with an older value (0.5 MeV) of the electromagnetic part of the neutron-proton splitting.

## Prior art not cited when this was written (added by the review of iteration 128)

The question of this iteration has been studied since 1997: Agrawal, Barr, Donoghue and Seckel (hep-ph/9707380); Jeltema and Sher (hep-ph/9905494); Damour and Donoghue (arXiv 0712.2968), who give 0.39 < v/v0 < 1.64 at fixed Yukawa couplings with the criterion that nuclei stay bound (m_u + m_d may rise by 64%); Jaffe, Jenkins and Kimchi (arXiv 0809.1647); Adams (arXiv 1902.03928). Known here from abstract pages and search summaries only. The upper edge above (2.4 to 2.7) uses the weaker criterion that the deuteron alone is bound, from one 2026 source; it is not a correction of the published edge. See [`../review-128.md`](../review-128.md).

## Reading and limits

An interval of s is not a probability and not a degree of fine-tuning: there is no prior on s. The splitting is a linear model; the electromagnetic part is taken to follow alpha at fixed Lambda. The deuteron condition rests on one source at one lattice spacing without electromagnetism, conflicts with an earlier one-ansatz source (unbinding near 50 MeV), and was not computed jointly with the stability of hydrogen: the two edges are independent bookkeeping. An exploratory run with four lines before the plan was written gave the same numbers for D1, D2 and D3 and is not used as a result.

## Post hoc: integer constants (not registered, no null, probe 164)

The owner asked about primes, factorials and Fibonacci numbers. In the 100 Feynman formulas the integer constants (exponents included) are 1 (43 times), 2 (124), 3 (13), 4 (15), 5 (2), 6 (1), 8 (1), 199 in all; 139 are prime, 183 are Fibonacci numbers or powers of two, 168 are factorials. All lie in 1 to 8, where almost every integer belongs to every one of these classes, so the count cannot tell them apart. A test would need a corpus with larger coefficients and a null of integers of the same size, registered beforehand; none exists in the repository. Nothing was found for primes, factorials or Fibonacci numbers; this is not evidence of absence.

## Post hoc: prime hyperspheres (not registered, probe 165)

An external proposal puts the direction (a, b, c, d) on the unit 3-sphere at integer points of the sphere of an odd prime p (Jacobi: 8(p+1) points; checked for six primes). Against 1088 points from prime shells up to 29, the same number of primitive points from composite shells and the same number of random points on S3, the mean angle from a random direction to the nearest point is 7.86, 7.56 and 8.29 degrees: the primes cover no better. The sets are dense, the same direction lies on the shells k^2 N, the norm depends on the basis (the change from (m_u, m_d) to (m_d - m_u, m_d + m_u) is not orthogonal), and no mechanism ties N to a measured quantity, so no registered test exists. The directions D1 to D5 of this iteration have norm squared 3, 1, 2, 1, 1; 10 of the 15 nonzero 0/1 vectors have a prime norm squared, so the prime norm of D1 means nothing. `experiments/2026-12-07-iter127/primesphere127.py`.
