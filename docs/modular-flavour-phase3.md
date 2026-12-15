# Modular flavour, quark link, asymptotic-safety Higgs: phase 3 (2026-12-15)

Status: **reported calculations from an external autonomous run, scripts and outputs archived in [`research/modular-flavour/`](../research/modular-flavour/README.md), to be reproduced in this repository.** This page fills the branch C row of [universal-research.md](universal-research.md) ("reproduce modular A4/S4/A5 neutrino models; count normalization and fit inputs") for A4 and S4, and adds the cross-sector tests that follow from the owner's hypothesis that the constants are linked. No sealed row is touched and [predictions.md](predictions.md) is unchanged. Classification: **unresolved, no seed candidate.**

## 1. The grammar that was counted
Modular-invariant models of the lepton sector with Γ = A4 or S4: weight-k modular forms as Yukawa structures, lepton doublet L in a triplet with weight kL in {1,2,3}, charged-lepton singlets in all census structures, the Weinberg operator or a type-I see-saw with N^c in a triplet. Generalised CP (gCP) makes the couplings real in a basis fixed by the antilinear map of the forms. The parameter count P is real parameters after absorbing one overall scale; a model is **predictive only if P is below the number of observables** (5: Δm²21/Δm²31, sin²θ12, θ13, θ23, δ).
- Census generator (186 models), validated against the published structures of Feruglio and Penedo-Petcov, and the published A4 benchmark W2 reproduced to 1e-4 (`V01_benchmark_W2.py`).
- See-saw generator (14 weight combinations exist, 12 valid, all gCP-clean), validated by covariance (residual 2.6e-14) and by model S2 of arXiv:2012.13390 reproduced to 7.6e-5 with the paper's own inputs. Code written by a sonnet agent and re-verified by the coordinator (gCP relation of the neutrino mass matrix to 1e-14 on independent couplings).
- Input data: NuFIT 6.0 (5 observables, both orderings), charged-lepton mass ratios at the pole; benchmark and quark tables extracted verbatim from the papers by a separate pass and checked by a second extraction (modular benchmarks 33 MATCH, 0 MISMATCH, 2 NOT FOUND; quark data 37 of 37).

## 2. Results (all with the control that could have removed them)
| step | what | result | reading |
|---|---|---|---|
| tau only, P = 2 | 19 A4/S4 Weinberg models (14 distinct) | 0 survivors; minimum chi2 274; sin²θ12 stuck near 0.49 | closed: the grammar is too rigid |
| gCP Weinberg, P = 4 | 24 models with three neutrinos, tau and two real couplings | all 24 reach chi2 <= 7.2 after polishing (the first pass gave 23 of 24; the difference was fit noise); **10 of 10 random targets drawn in a box of plausible values (with NuFIT-size errors) are fitted too** | fits, not evidence: too flexible |
| see-saw, P = 3 | the two predictive A4 see-saw models x 17 charged-lepton structures = 34 combinations | 22 of 34 reach chi2 <= 11.83 (19 in the first scan, 3 more after a larger rescan); **7 of 10 random targets are also fitted by some combination** | fits, not evidence; less flexible than P = 4 but still too flexible |
| quark link | the same tau used for up and down quark rows, n_i = 1 | 0 of 599 pairs; best chi2 5224 (CKM angles and phase unreachable) | closed for P_quark = 0; literature unified models use 14 to 16 parameters for 22 observables |
| asymptotic-safety Higgs | lambda = beta_lambda = 0 at a transition scale k_tr | at k_tr = M_Pl: 29 sigma away. With k_tr free (about 4e17 GeV) and alpha_s a nuisance: chi2 3.4 to 8.8 for 1 dof, depending on the top-mass input | natural scale falsified; free scale not excluded, **not predicted** |
| numerology | simple forms; Koide Q = 2/3 | no excess over the null; Koide for charged leptons is post hoc (look-elsewhere P about 0.003 for the family, about 8e-5 for the Koide formula alone) and fails for quarks and neutrinos | agrees with lead 31 |
| GUT mass relations | b/tau = 1, s/mu = 1/3, d/e = 3 with a common correction factor | consistent at 20% theory error; the one-factor hypothesis is post hoc, p between 0.15% and 10% depending on the width of the null window | a hint list entry, not a finding |

## 3. What failed in the process (kept visible)
- A red-team review by a separate model found 12 issues; the two high ones were checked and accepted. (1) The asymptotic-safety result depended on the top mass: the "2.75 sigma" used Mt = 173.34 ± 0.82; with Mt = 172.57 ± 0.42 and no alpha_s nuisance chi2 is 11.95, with an alpha_s nuisance 8.77. (2) The "4.7%" null fraction for the GUT hint was a pass rate, not a p value, and it swung from 27.7% to 0.5% with the null window.
- Withdrawn: the "cluster at δ about 208" in the gCP survivors (mostly duplicate models, and circular), and the sentence that the quark grammar "is not too flexible" (the control used the real, tiny CKM errors).
- Search limits: 40 Nelder-Mead starts were not enough; the mock-recovery control failed for 2 of 4 combinations and the rescan with 120 starts moved 3 of 15 non-passing combinations into the pass set. Chi2 values of the combinations that did not pass are upper bounds. Six combinations did not move at all (chi2 93 to 1130) and look like true local floors.
- A promised positive control for the quark census (recovery of a mock point) was not in the script; it was run afterwards and is disclosed in the notebook.

## 4. Archived model predictions (not evidence, not sealed)
These are the best points of the see-saw fits, kept so that future measurements can be compared with them. None of these combinations survives the random-target control, so a match would not confirm the grammar.
| model | ordering | Σm_ν (eV) | m_bb (meV) | δ (deg) |
|---|---|---|---|---|
| A4, kL = 2, N^c triplet kN = 0 (best chi2 0.095) | inverted | about 0.113 | about 48 | about 263 |
| A4, kL = 1, N^c triplet kN = 1 (chi2 3.7 to 4.6) | normal | about 0.067 | about 0 | about 207 |
The gCP Weinberg survivors give Σm_ν between 0.076 and 0.42 eV (many near 0.084 to 0.117 eV). A measurement of m_bb well below 10 meV with Σm_ν below 0.07 eV would exclude the inverted point only.

## 5. Where this leaves the linked-constants question
Neutrino data alone cannot discriminate these grammars (they are either too rigid or too flexible), the first cross-sector link (lepton to quark through a common tau at P_quark = 0) fails by about 5000 in chi2, and the one-parameter Higgs-criticality link survives only with a free scale. What would change the picture: a model with P below half the number of observables that also fails to fit random targets (negative-control rate below 5%); a measurement of δ, Σm_ν or m_bb outside the archived ranges; A5; a mechanism that predicts k_tr or the common factor of the GUT relations. Open from the run: the branch-ranking bandit gives high weight to recently falsified branches (a design decision for the owner), a recovery control of the paper's tau from random starts, the Σm_ν tension with the DESI-type cosmological bounds is not used as a constraint.

## 6. Caveats specific to this import
- Alpha_s = 0.1180 ± 0.0009 and Mt scenarios in `K22b` were typed by the author of the run, not read from a source file.
- The effective number of degrees of freedom in the fits is smaller than the nominal one (discrete model, ordering and branch choice): pass thresholds are not calibrated p values; the random-target control is the calibration.
- The run was done with its own conventions (K, D, N, R step names); the cross reference to this repository's iteration numbering has not been made.
