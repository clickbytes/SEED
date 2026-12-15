# R03 FROZEN SPEC — minimal A4 modular neutrino model (Feruglio 1706.08749), written BEFORE any fit

Hypothesis: the weight-2 A4 modular Weinberg model (after charged-lepton masses are fixed by alpha,beta,gamma)
  predicts held-out neutrino observables with fewer free parameters than the anarchic/generic baseline.
Parameters (to be confirmed from agent's a4_lepton_model.py): tau (2 real), neutrino coupling ratio g2/g1
  (1 or 2 real), overall neutrino scale (1 real); charged-lepton alpha,beta,gamma fixed by m_e, m_mu, m_tau exactly
  (3 real, 3 observables: no predictive power, accounted in L(params)).
Observables: r=dm21^2/dm31^2, s12^2, s13^2, s23^2, delta_CP, dm31^2 (scale), Sum m_nu (derived).
SPLIT (frozen): CALIBRATION = {r, s12^2, s13^2, dm31^2}; VALIDATION = {s23^2}; RESERVED_TEST = {delta_CP, Sum m_nu < Planck bound}.
  Reserved test not inspected during model development; touched once.
Data: NuFIT best-fit/1sigma, taken only from sources/data_neutrino_leptons.json (provenance-checked by coordinator).
  Likelihood: Gaussian chi^2 per observable (symmetrised sigma); caveat: NuFIT errors are asymmetric/non-Gaussian, correlations ignored
  -> declared approximation.
Baselines: (B1) anarchic: random complex symmetric Weinberg matrix, same number of fitted parameters, fit calibration, evaluate held-out;
  (B2) random-structure control: replace Y_i(tau) by random complex triplet obeying NO modular structure, same parameter count.
Controls: modular-covariance check of the implementation (from agent tests); fit stability across >=50 random starts;
  results at tau and at its modular images identical.
Pass: model fits CALIBRATION within 2 sigma each AND |s23^2 pred - obs| <  2 sigma AND the held-out hit rate of the model beats the
  B1/B2 hit rate by > 3x at the same tolerance. Report delta_CP and Sum m as prospective-style (retrospective, not blind).
Fail: calibration unreachable (chi2 > 4 per calibrated obs) OR validation miss > 3 sigma OR no advantage over B1/B2.
Multiplicity: this specific model only (one structure); no model selection among A4/S4/A5 inside this run; counted: 1 model.
Budget: <=200 optimisation starts, <=5 min CPU. Stop on completion.
Information accounting reported separately in R03_accounting (parameter count x precision, imported group/weights/field assignment).

---
## AMENDMENT 1 (2026-12-14, BEFORE any fit was run; no neutrino-observable fit existed at this time)
Reason: implementation by sonnet agent (a4_lepton_model.py, verified vs paper benchmarks) shows the paper's pure Weinberg model
(Example 1, eqs 35-38) has NO g1,g2 and all dimensionless neutrino observables depend on tau only (2 real parameters);
g1,g2 belong to the see-saw Example 3 (eq 52). The spec above is therefore split:
- R03a (this run): Example 1, parameters = tau only (2 real). Charged leptons diagonal in the implemented basis (matches paper's eq 40
  benchmark only with a 2<->3 row swap, so the 6 row permutations of the PMNS rows are a DISCRETE choice: counted as multiplicity 6).
  Observables from the model: r=dm21^2/|dm_atm^2| (paper definition), s12^2, s13^2, s23^2, delta_CP, alpha21, alpha31, ordering.
  Data: NuFIT 6.0 IC24 NO (sources/data_neutrino_leptons.json), symmetrised sigmas: r=0.0298 (sigma 2.7% rel), s12^2 0.308±0.0115,
  s13^2 0.02215±0.00057, s23^2 0.470±0.015, delta 212±34 deg (NuFIT asymmetric; symmetrised mean of +26,-41 -> declared approximation).
  Calibration = {r, s12^2, s13^2} (3 observables) with 2 parameters (=> overdetermined, 1 d.o.f. already tests the model).
  Validation = {s23^2}. Reserved = {delta_CP}. Required ordering: normal.
  Staged evaluation: stage 1 calibration; if chi2_cal/dof fails, STOP and record FAIL without looking at validation/reserved.
  Pass stage 1: min chi2 over (tau, perm) <= 9 (3 obs, <=3 sigma each aggregate) ; fail otherwise.
  Search: global grid over fundamental domain |Re tau|<=0.5, |tau|>=1, Im tau in [0.866, 3.0] (grid 300x240) x 6 perms, then local
  Nelder-Mead polish from the best 20 grid points. Multiplicity: 6 perms x ~1.4e5 grid evaluations are NOT independent trials of a
  formula; but report min chi2 against a matched random control (Appendix: same pipeline with Y1,Y2,Y3 replaced by random complex
  triplets, 20 draws) to show how often a "fit" of this quality arises by chance.
- R03b (later, separate spec): Example 3 see-saw (4 physical dimensionless parameters: tau (2) + complex g2/g1 (2) ... + alpha/gamma,beta/gamma
  fixed by charged-lepton ratios), agent found benchmark = inverted ordering.
