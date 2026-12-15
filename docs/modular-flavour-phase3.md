# Modular flavour, quark-only closure, FOUNDATION forms: phase 3 (2026-12-15, corrected after review)

Status: **reported calculations from an external autonomous run, scripts and outputs archived in [`research/modular-flavour/`](../research/modular-flavour/README.md), to be reproduced in this repository; SEED-G dependency audit pending.** Provenance (origin commit, SHA-256 of results and sources, rerun commands, evidence maturity on the 0-5 scale): [`research/modular-flavour/PROVENANCE.md`](../research/modular-flavour/PROVENANCE.md). This page fills the branch C row of [universal-research.md](universal-research.md) ("reproduce modular A4/S4/A5 neutrino models; count normalization and fit inputs") for A4 and S4, and adds the cross-sector tests that follow from the owner's hypothesis that the constants are linked. The two lepton and quark census results are kept on a separate page, [modular-flavour-results-pending.md](modular-flavour-results-pending.md), because they wait for the import gate ([uv-session-handoff.md](uv-session-handoff.md), step 4). No sealed row is touched and [predictions.md](predictions.md) is unchanged. Classification: **unresolved, no seed candidate.** This page replaces an earlier version that contained a "29 sigma" headline, a "quark link" claim and wrong archived-prediction rows; those statements are withdrawn below.

## 1. The grammar that was counted
Modular-invariant models of the lepton sector with Γ = A4 or S4: weight-k modular forms as Yukawa structures, lepton doublet L in a triplet with weight kL in {1,2,3}, charged-lepton singlets in all census structures, the Weinberg operator or a type-I see-saw with N^c in a triplet. Generalised CP (gCP) makes the couplings real in a basis fixed by the antilinear map of the forms. The parameter count P is real parameters after absorbing one overall scale; a model is **predictive only if P is below the number of observables** (5: Δm²21/Δm²31, sin²θ12, θ13, θ23, δ).
- Census generator (186 structures, at most 167 distinct; not all of them were fitted, see the results page), validated against the published structures of Feruglio and Penedo-Petcov, and the published A4 benchmark W2 reproduced to 1e-4 (`V01_benchmark_W2.py`).
- See-saw generator (14 weight combinations exist, 12 valid, all gCP-clean), validated by covariance (residual 2.6e-14) and by model S2 of arXiv:2012.13390 reproduced to 7.6e-5 with the paper's own inputs. Code written by a sonnet agent and re-verified by the coordinator.
- Input data: NuFIT 6.0 (5 observables, both orderings), charged-lepton mass ratios at the pole; benchmark and quark tables extracted verbatim from the papers by a separate pass and checked by a second extraction (modular benchmarks 33 MATCH, 0 MISMATCH, 2 NOT FOUND; quark data 37 of 37).

## 2. Results (all with the control that could have removed them)
| step | what | result | reading |
|---|---|---|---|
| tau only, P = 2 | 19 A4/S4 Weinberg models (14 distinct) | 0 survivors; minimum chi2 274; sin²θ12 stuck near 0.49 | closed: the grammar is too rigid |
| gCP Weinberg, P = 4 | 24 models (at most 21 distinct classes) | all 24 reach chi2 <= 7.2; 10 of 10 random targets are fitted too | fits, not evidence: too flexible; detail and the random-target box in [modular-flavour-results-pending.md](modular-flavour-results-pending.md) |
| see-saw, P = 3 | 2 predictive A4 models x 17 charged-lepton structures (about 5 independent survivors) | 22 of 34 reach chi2 <= 11.83; 7 of 10 random targets are fitted by some combination | fits, not evidence; the control used a weaker search than the data fit |
| quark-only closure | single-coupling census rows as quark matrices, tau fitted to the 4 CKM numbers, quark mass ratios imposed | 0 of 599 pairs; best chi2 5224 | quark-only; **the lepton-quark link through a common tau was not tested** (section 5) |
| FOUNDATION forms | F1-end, F1+F2-end, tangency, with sourced inputs (K22c) | section 4 | two agreements with this repository; FOUNDATION stays open |
| numerology | simple forms; Koide Q = 2/3 | no excess over the null; Koide for charged leptons is post hoc (section 7) | consistent with lead 31 |
| GUT mass relations | b/tau = 1, s/mu = 1/3, d/e = 3 with a common correction factor | consistent at 20% theory error; the one-factor hypothesis is post hoc, p between 0.15% and 10% depending on the width of the null window (review recomputation, section 8) | a hint list entry, not a finding |

## 3. What failed in the process (kept visible)
- A red-team review by a separate model found 12 issues; the two high ones were checked and accepted: the asymptotic-safety result depended on the top mass, and the "4.7%" null fraction for the GUT hint was a pass rate, not a p value (it swung from 27.7% to 0.5% with the null window).
- A second review (cross-repository and independent, 2026-12-15) found and corrected: the "29 sigma" headline, the "quark link" naming, the archived-prediction rows, the Koide numbers, findings promoted before the import gate, and inputs typed from memory.
- Withdrawn: the "cluster at δ about 208" in the gCP survivors (mostly duplicate models, and circular); the sentence that the quark grammar "is not too flexible" (the control used the real, tiny CKM errors); "29 sigma" as a headline (section 4).
- Search limits: 40 Nelder-Mead starts were not enough; the mock-recovery control failed for 2 of 4 combinations and the rescan with 120 starts moved 3 of 15 non-passing combinations into the pass set. Chi2 values of the combinations that did not pass are upper bounds.
- A promised positive control for the quark census (recovery of a mock point) was not in the script; it was run afterwards and is disclosed in the notebook.

## 4. FOUNDATION forms with sourced inputs (K22c)
The run tested the forms of [foundation.md](foundation.md) (F1 and F2 at an end point, tangency) with the asymptotic-safety setup as the motivation. The earlier statements ("natural scale falsified, 29 sigma; free scale not excluded") are replaced by the K22c computation (`K22c_sourced_inputs.py`, inputs from `data/pdg-2024/values.md` of clickbytes/SEED: alpha_s 0.1180 ± 0.0009, Mt direct 172.57 ± 0.29, Mt pole 172.4 ± 0.7, MW 80.3692, and this lab's Mh 125.20 ± 0.11).

| form | K22c result | this repository |
|---|---|---|
| F1-end: λ(M_Pl) = 0 | critical Mt = 170.973 GeV | E1: 170.97 ± 0.48; independent engine agrees to 0.003 GeV |
| F1+F2-end at M_Pl (λ = β_λ = 0) | (Mt*, Mh*) = (174.21, 132.03) GeV | [lambda-verdict.md](lambda-verdict.md): Mh 131.97, **4.4 σ**; agreement 0.06 GeV |
| tangency (λ = β_λ = 0 at a free scale; the forms of DESSERT P14/P15) | μ* = 4.8e17 GeV (alpha_s fixed); Mt* = 170.95 GeV | lab μ* = 4.8e17 GeV; Mt* 170.776 GeV (difference 0.17 GeV) |

- The earlier "29 sigma" was the same point as the F1+F2-end row (Mh near 132 GeV) measured with the experimental Mh error only. It is **withdrawn as a headline**; the reference statement is the 4.4 σ of lambda-verdict.md. F2-end depends on the end-scale convention.
- Tangency chi2 as a function of the top-mass reading (1 degree of freedom; alpha_s fixed / alpha_s as a nuisance):

| top-mass reading | alpha_s fixed | alpha_s nuisance |
|---|---|---|
| T1: direct Mt 172.57 ± 0.29 read as the pole mass | 30.6 | 12.6 (alpha_s pull +2.7 σ) |
| T2: T1 plus 0.5 GeV MC-versus-pole definition uncertainty | 7.9 | 5.8 |
| T3: cross-section pole mass 172.4 ± 0.7 | 4.3 | 3.5 |

  Reading: in the SM alone the tangency is excluded if the direct (Monte Carlo) top mass is read as the pole mass with its quoted error, and viable if a definition uncertainty of 0.5 GeV or more is allowed or the cross-section pole mass is used. This is the same dependence as DESSERT P7 (3.5 σ; 2.4 σ with an extra half GeV).
- Tangency is 2 conditions minus 1 free scale = **1 net relation** Mt(Mh, alpha_s); an earlier "0 net" was wrong.
- FOUNDATION as a whole is **not touched**: it remains an open, input-dependent path, consistent with DESSERT P7. No row of [foundation.md](foundation.md) changed; these numbers are not entered there until they are rerun in this repository.
- Earlier K22/K22b values (chi2 3.4 to 8.8 and 11.95, with alpha_s 0.1184, Mh 125.15 ± 0.24 and Mt 173.34 ± 0.82 or 172.57 ± 0.42) are superseded by the table above.

## 5. Quark-only closure and the link that was not tested
- The K13 test fits tau to the four CKM numbers with the quark mass ratios imposed exactly (the earlier phrase "six quark masses fitted" was wrong). It is a **quark-only** closure for single-coupling census rows; it says nothing about whether the lepton tau and a quark tau coincide. The earlier claim "the first cross-sector link fails by about 5000 in chi2" is withdrawn.
- Convention check (K13b): K13's CKM extraction reproduces Model B of arXiv:2012.13390 (A4, Q ~ 3) to 3.5e-4 in the angles and 0.0006 degrees in delta; no bug. Model B fits because some rows carry two couplings. The next gate is one extra coupling per quark row.
- The analytic bounds of the earlier A4 study ([`research/electron-proton-seed/a4-composite-seed`](../research/electron-proton-seed/a4-composite-seed/README.md)) concern Y = a D C with all rows of weight 2 and a common circulant C; they do not apply to K13's grammar and do not explain its closure.
- The only cross-sector fact of the run is an open positive hint: Model A (arXiv 2409.15823) has lepton-only tau = -0.192 + 1.083i and quark-only tau = -0.201 + 1.057i, within about 0.03 (the quark-only fit has 10 data for 10 parameters; chance not quantified). E7's tau (-0.2005 + 1.0578i, Criado and Feruglio 2018, model 2) is within 0.002 of Model A's quark-only tau; whether this is a source relation was not checked.
- Literature models that unify leptons and quarks use 14 to 16 parameters for 22 observables.

## 6. Archived model predictions (not evidence, not sealed)
These are best points of fits, kept so that future measurements can be compared with them. None of these combinations survives the random-target control, so a match would not confirm the grammar.
| model | ordering | Σm_ν (eV) | m_bb (meV) | δ (deg) |
|---|---|---|---|---|
| A4 see-saw, kL = 2, N^c triplet kN = 0, best chi2 0.095 | inverted | 0.101 | 46 | 279 |
| A4 see-saw, same model, chi2 0.25 point | inverted | 0.113 | 48 | 263 |
| A4, kL = 1, N^c triplet kN = 1 (chi2 3.7 to 4.6) | normal | about 0.067 | about 0 | about 207 |
The earlier table gave the 0.25 point's observables to the 0.095 row; both are corrected. The gCP Weinberg survivors give Σm_ν between 0.076 and 0.355 eV after polishing (0.076 to 0.42 eV in the unpolished set), plus one unphysical point at 383.8 eV that is flagged and dropped; 18 of the 24 are below 0.12 eV and none is below the DESI 2025 ΛCDM bound of 0.064 eV (value as quoted in the lines of [predictions.md](predictions.md) on E6 and E7, "0.064 eV at 95%"). As for E6 and E7, these sums are therefore excluded if dark energy is a constant and allowed if it evolves (bound 0.163 eV, passed only by the 0.18 to 0.355 eV points and the unphysical one). A measurement of m_bb well below 10 meV with Σm_ν below 0.07 eV would exclude the inverted points only.

## 7. Numerology and Koide
Numbers read from `N02_koide.json` and `N04_koide_lookelsewhere.json`:
- single-formula chance for the charged-lepton Koide relation: p = 1.15e-5 with a null window of factor 10, 2.5e-6 with the wide window; the family look-elsewhere P = 0.0026 (about 0.003). The earlier "about 8e-5" was a reviewer estimate and is withdrawn.
- Reconciliation with this repository: lead 31 gives 0.14% for the lepton triple as a post hoc absolute-distance chance (survives), 42% for (c, b, t) and 10% for the Cabibbo pair; negatives 13Z2 says three of four quark triples are 14 to 127 sigma off, (c, b, t) within 2.7 sigma with 1 to 3% chance per triple and mixed mass schemes; summary items 6 and 38 give 0.2 to 0.6% within the six-member family. The different probabilities answer different nulls (single formula, family, absolute distance), not different data. They agree in kind: Koide for the lepton triple is post hoc, one relation, no mechanism.
- Quarks: "fails for quarks" is replaced by the scheme-dependent statement: for (u, c, t) Q = 0.849; the other triples as in negatives 13Z2.

## 8. Inputs, recomputations and a pointer to the other phase results
- **Inputs typed from memory** that entered results: alpha_s (0.1184 in R08F; 0.1180 ± 0.0009 in K22b, which coincides with PDG), MW 80.384 (R08F), Mh 125.15 ± 0.24 (R08F, K22, K22b; this lab uses 125.20 ± 0.11), the N01 numerology targets, and the quark masses in N02. K22c supersedes the K22 and K22b numbers (section 4); the N01 and N02 inputs have not yet been replaced by sourced values. R08F and R08F2 are a second implementation used as an independent check, not the engine of record; the K22c central point has not yet been run with this repository's engine of record.
- **Review recomputations** (numbers that existed only in the review): archived in `research/modular-flavour/experiments/review_n05b_windows.py` (output `results/review_n05b_windows.json`: window p values 0.15% to 10%, pass rates 27.7, 4.7, 1.1, 0.5%) and `review_k22_fixed_alphas.py`. They are labelled review recomputations, not run results.
- **Phase 1-2 results in the tree** (R05a and R05b: SM gauge unification fails with a 3.7% spread of the three couplings, MSSM-like one-loop running above 1 TeV brings the alpha3 miss from 33% to 3.75% but fails the run's frozen 1.8% criterion (R05b); R03a and R03c: accounting of the A4 and S4 Weinberg models) are not summarised on this page and are **not reconciled** with [constants-map.md](constants-map.md) or [summary.md](summary.md) item 26 (gauge couplings do not meet, 77 sigma). Treat them as imported and unreconciled.

## 9. Relation to sealed rows
No sealed row's kill line is met or changed by this page.
- **E1** (λ(M_Pl) = 0, Mt 170.97 ± 0.48): K22c's independent engine reproduces the critical Mt to 0.003 GeV (section 4). This is an agreement of implementations, not a new test.
- **E5** (asymptotic safety, Shaposhnikov and Wetterich, Mh with ± 2.2 GeV): unchanged; the 2.2 GeV is E5's own prediction error, not a criticality error. The run's criticality forms are the forms of foundation.md, not E5.
- **E6, E7, E8** (modular flavour predictions, one modulus; leads 43, 46 and 48 for the context of criticality, antimatter and symmetric points): they are fit-based predictions of the class whose fits the random-target control calls uninformative. The result bears on **how a fit of this grammar is read**, not on the sealed predictions: E6 and E7 are fixed rows from published models, their outcomes against data are as already written in predictions.md. Their dependence on Σm_ν is as for the archived points in section 6. E7's tau is close to Model A's quark-only tau (section 5; source relation not checked).
- Lead 50 is linked to leads 46 to 48 and to E8 in [leads.md](leads.md).

## 10. Where this leaves the linked-constants question
Neutrino data alone cannot discriminate these grammars (too rigid at P = 2, too flexible at P = 3 or 4). The lepton-quark link through a common tau is untested; the quark-only closure for single-coupling rows is the only quark result. The FOUNDATION forms agree with this repository in two places and remain an open, input-dependent path. What would change the picture: a model with P below half the number of observables that also fails to fit random targets (negative-control rate below 5%); the one-extra-coupling gate for the quark rows, motivated by Model B; a measurement of δ, Σm_ν or m_bb outside the archived ranges; A5; a mechanism that predicts the common factor of the GUT relations. Open from the run: the branch-ranking bandit gives high weight to recently falsified branches (a design decision for the owner); a recovery control of the paper's tau from random starts; the Σm_ν tension with the DESI-type cosmological bounds is not used as a constraint.

## 11. Caveats specific to this import
- The effective number of degrees of freedom in the fits is smaller than the nominal one (discrete model, ordering and branch choice): pass thresholds are not calibrated p values; the random-target control is the calibration.
- The run was done with its own conventions (K, D, N, R step names); the cross reference to this repository's iteration numbering has not been made.
- Nothing here was run in this repository. Import gate (uv-session-handoff.md): step 1 (recover original archives) first; R07 and R07b (Litim-Sannino) are available for step 2 only after step 1. The SEED-G dependency audit is pending.
