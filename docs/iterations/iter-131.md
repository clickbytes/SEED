# Iteration 131 plan (2026-12-07): the owner's spectral seed, D(s) psi_n = lambda_n(s) psi_n

Proposal of the owner: one operator D depending on one number s; the dimensionless parameters of physics are functions of its eigenvalues, P_n(s) = F_n(lambda_1(s), lambda_2(s), ...). Written and committed before the script is run.

## What can and cannot be tested

As written the statement has no content: any finite list of numbers is the spectrum of some operator (a diagonal matrix), and the functions F_n are free. It becomes a claim only when D and F are fixed with fewer bits than the numbers they produce. This iteration tests the cheapest fixed choices and states what the information budget allows; it cannot test "some operator exists".

The only free inputs precise enough to test anything are the charged-lepton masses (the quark masses carry about 7 bits each, iteration 119): r1 = m_mu/m_e = 206.7682827(46), about 24 bits, and r2 = m_tau/m_mu = 16.8170(11), about 13 bits (values of the ledger).

## Part A: fixed operators, no parameter

Nine textbook spectra, index 1 to 30: harmonic oscillator (n - 1/2), Coulomb (1/n^2), box (n^2), sphere S2 (n(n+1)), sphere S3 (n(n+2)), circular drum (squares of the zeros of J0), linear potential (zeros of the Airy function), the imaginary parts of the zeros of the zeta function, and the integers (n). A mass is lambda^p with p = 1/2, 1 or 2 (a Laplacian gives mass squared, a Dirac operator mass). A hit: a ratio of two eigenvalues within 3 sigma of r1. Tries: 9 x 3 x 435 = 11,745 ratios above 1.

## Part B: one-parameter families D(s)

Five closed-form families: Poschl-Teller (s - n)^2; Morse (n + 1/2) - (n + 1/2)^2/(2s); Coulomb with a quantum defect 1/(n - s)^2; a circle with a bulk mass sqrt(n^2 + s^2); a sphere of continuous dimension n(n + s). Index 0 to 12, powers 1/2, 1, 2. For each family, power and ordered triple of distinct indices: every s at which the first two eigenvalues give r1 exactly, then a hit if the third gives r2 within 3 sigma. This is the form of the proposal with the smallest number of free choices: one number fitted, one number predicted.

## Controls, null, gates

- **Planted control (SP-G0)**: the pair (r1, r2) generated from the Morse family at s = 7.3, indices (0, 2, 5), p = 1, with the same tolerances, must be found in part B; and a ratio taken from the drum spectrum must be found in part A.
- **Null**: 400 random targets, log-uniform in [10, 3000] for part A; 400 random pairs with r1 log-uniform in [10, 3000] and r2 in [2, 100] for part B; the same relative tolerances.
- **SP-G1** (part A): the number of hits on r1 exceeds the 99th percentile of the null.
- **SP-G2** (part B): the number of hits for the measured pair exceeds the 99th percentile of the null.

Reading fixed in advance: gates not met means that these fourteen families at these indices do not produce the lepton masses, and nothing about operators not on the list. A gate met is a lead, to be repeated with the tau mass at its next measurement (watch list, E.1), not a finding. The nearest misses are printed for information only. This is one registered probe on a proposal of the owner; it does not reopen numerical searches on the inputs (stopping rule of the report).
