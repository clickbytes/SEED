# Iteration 104 report (2026-12-06)

Plan: [`iter-104.md`](iter-104.md). Output: `experiments/2026-12-06-iter104/output-iter104.txt`. Probe 139.

## 1. alpha at low energy determines alpha at the Z mass (closes)

| step | value |
|---|---|
| leptons, one loop: e, mu, tau | 0.017435 + 0.009178 + 0.004808 = 0.031421 |
| hadrons (measured, PDG) | 0.02783 |
| on-shell alpha(M_Z)^-1 | 128.916 |
| MS-bar alpha-hat(M_Z)^-1, computed | **127.931** |
| PDG | 127.930 ± 0.008 |

Gate (within 0.05): **met**, difference +0.001. The "constant" 1/137 becomes 1/127.93 at 91 GeV; 47% of the change comes from virtual electrons, muons and taus (computed here from their masses), 42% from hadrons (measured, not computed), 11% from the convention of the scheme. This is a relation that closes: alpha at one energy follows from alpha at another plus the masses of the charged particles.

## 2. Do the three forces meet? (unification test)

Couplings at M_Z in GUT normalisation: alpha_1^-1 = 59.005, alpha_2^-1 = 29.589, alpha_3^-1 = 8.475. Gap Delta = alpha_3^-1 - alpha_1^-1 at the scale where alpha_1 = alpha_2; input uncertainty from 2,000 (one-loop) or 300 (two-loop) Monte Carlo draws.

| model | loops | alpha_1 = alpha_2 at | Delta | verdict (written before) |
|---|---|---|---|---|
| Standard Model | 1 | 1.0e13 GeV | -5.60 ± 0.07 (-83 sigma) | **miss** |
| Standard Model | 2 | 1.1e13 GeV | -4.92 ± 0.06 (-77 sigma) | **miss** |
| MSSM, M_S = 1 TeV | 1 | 9.6e15 GeV | -0.62 ± 0.07 | near miss |
| MSSM, M_S = 1 TeV | 2 | 1.5e16 GeV | +0.20 ± 0.06 | near miss |
| MSSM, M_S = 0.5 TeV | 2 | 1.8e16 GeV | +0.36 ± 0.06 | near miss |
| MSSM, M_S = 3 TeV | 2 | 1.0e16 GeV | -0.05 ± 0.06 | meet |

Read as a prediction (shift alpha_3^-1 at M_Z by -Delta, linear approximation): exact unification would require alpha_s(M_Z) ≈ 0.071 (SM one loop) or 0.075 (SM two loop), against the measured 0.1180 ± 0.0009; with supersymmetric particles at 1-3 TeV it would require 0.117-0.121.

## Reading

- **In the Standard Model the three forces do not meet**: the strong coupling cannot be derived from the electromagnetic and weak ones by running them up. alpha_s stays an independent input. This is the textbook result, reproduced here from PDG 2024 inputs.
- **With supersymmetric partners at about 1-3 TeV they meet**, to the precision of this calculation, and alpha_s would follow from the other two to a few percent. Supersymmetric particles have not been found at the LHC; the "meet" depends on an unobserved threshold (Delta moves by 0.4 between 0.5 and 3 TeV), and two-loop Yukawa terms and high-scale thresholds were neglected. This is a hypothesis-conditional relation, labelled **proposed** in the constants map.
- Caveat: the two-loop coefficients and the MSSM coefficients are the standard textbook values, typed from memory and not checked against a source in this iteration; the one-loop SM result does not depend on them.
