# Iteration 103 report (2026-12-06)

Plan: [`iter-103.md`](iter-103.md). Output: `experiments/2026-12-06-iter103/output-iter103.txt`. Probe 138. Data: CODATA 2022 (`data/codata-2022/`), PDG 2024 (`data/pdg-2024/values.md`).

## 1. Relations inside CODATA (by construction)

All ten close to within 0.04 of their stated uncertainty (Rydberg -0.025, Bohr radius 0.014, Hartree -0.025, classical electron radius -0.033, Compton 0.000, Bohr magneton 0.009, epsilon_0 0.021, mu_0 -0.026, Stefan-Boltzmann exact, on-shell weak mixing angle -0.017). Expectation met. These relations carry no test of physics here: CODATA imposes them. They show that eight atomic constants are alpha, m_e and the exact SI constants rewritten.

## 2. Relations between independent measurements

| relation | difference | verdict (thresholds written before) |
|---|---|---|
| alpha from the electron magnetic moment (QED) vs Rb recoil | -2.15 sigma | tension |
| alpha from the electron magnetic moment vs Cs recoil | +3.89 sigma | tension |
| **alpha from Rb recoil vs Cs recoil** | **+5.49 sigma** | **does not close** |
| M_W average without CDF II vs SM prediction | +0.93 sigma | closes |
| **M_W from CDF II vs SM prediction** | **+4.53 sigma** | tension |
| M_W average with CDF II vs SM prediction | +3.08 sigma | tension |
| muon anomaly, experiment vs SM (PDG 2024, data-driven hadronic part) | +3.23 sigma | tension; **status changed in 2025**: with the lattice-QCD hadronic term of the Theory Initiative White Paper 2025 the SM agrees with the final Fermilab result, while the two hadronic evaluations disagree with each other (news sources, paper not read) |
| Koide relation: m_tau predicted from m_e and m_mu vs CODATA m_tau | +0.91 sigma (1776.969 vs 1776.86 ± 0.12 MeV) | closes, with no theory behind it |

Correlations were ignored; for the alpha comparisons this is safe (different experiments), for M_W the SM prediction and the measurement share no data beyond the fit, as in the PDG table.

## Reading

- The places where a dependency **does not close or is in tension** are, in this table, all on the measurement side: two atom-interferometry experiments disagree with each other about alpha, and one W-mass measurement disagrees with the others and with the SM. None of them is, at present, a sign of a missing piece of theory; each could be an unrecognised systematic error. That is the usual reading in the literature, and it is not settled.
- The one relation with **no theory that closes anyway** is Koide's: Q = 0.6666605 against 2/3, the tau mass predicted to 0.9 sigma. It was already the only survivor of the project's meter (F003 context).
- The map with every edge labelled is in [`docs/constants-map.md`](../constants-map.md).
