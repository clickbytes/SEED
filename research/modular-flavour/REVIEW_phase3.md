# Adversarial review, phase 3 (D1 stage 3, K2.2, K1.3a, N04, N05b)

Checks were small independent python recomputations from results/*.json. No other file was edited.

1. [HIGH] K2.2: the "marginally viable, 2.75 sigma" verdict depends on a stale m_t.
   - Evidence: experiments/K22_as_higgs.py uses Mt=173.34 with sigma hypot(.76,.3)=0.817. The same section quotes the modern 172.57 (PDG 2024) for SW eq.12.
   - I recomputed the minimum chi2 over the saved k_tr grid (results/K22_as_higgs.json rows): 10.0 with the old Mt, 16.7 with Mt=172.57 and sigma hypot(.29,.3), 28.0 with sigma 0.29.
   - With the modern Mt the frozen 3-sigma criterion fails on the grid. The grid is coarse (0.25 dex), so the refined minimum would be somewhat lower, but the verdict flips or sits at the margin.
   - Fix: redo the refined fit with the modern Mt, state that the verdict depends on this input, and report the old-Mt result as a sensitivity case.

2. [MEDIUM] K2.2: the pass criterion and the dof do not match.
   - Evidence: the frozen PASS is a box (|dMt|<3 and |dMh|<3), equivalent to chi2 up to 18 for 2 dof. The model has 1 free parameter (1 dof, threshold 9).
   - The grid point at 3.8e17 has chi2 = 10.0 (> 9) yet passes the box. The refined value of 7.56 is only quoted as "p=0.006", which is correct arithmetic: sqrt(7.56)=2.75 and sf=0.00597.
   - Treating k_tr as one parameter is fine for the 1-D curve. But alpha_s, the 3-loop theory error and the 5 gravity inputs are not varied or included, so the chi2 is underestimated. "2.75 sigma, marginal" is not a calibrated statement.
   - Fix: use a chi2 <= 9 (1 dof) criterion, add an alpha_s nuisance and a theory error on Mh, or call the result "not excluded at the level of the known uncertainties".

3. [HIGH] N05b: the "4.7% null fraction" is the wrong statistic and depends on an arbitrary range.
   - Evidence: the fraction is P(null chi2 <= 11.83), which measures how often a random triple passes the 3-sigma gate. It is not a p-value for the observed chi2=3.66.
   - Recomputed with the same covariance (null range factor 3 / 1.5 / 10 / 30): the gate passes 4.7% / 27.7% / 1.1% / 0.5% of the time. The 4.7% is tied to the "factor 3" window. P(chi2 <= 3.66) is 1.5% / 10% / 0.35% / 0.16%.
   - The test power is set mostly by x3, whose log sigma is 13.6% (x1 1.3%, x2 5.7%).
   - Fix: report the null as a function of window width, or use a physically motivated alternative (e.g. SU(5)-violating ratios drawn from a threshold-correction prior).

4. [MEDIUM] N05b: GLS algebra and covariance.
   - The algebra is correct: A rows (R_b = mb/mtau; R_s = mb*sb/(mtau*mm); R_d = mb*sb*ds/(mtau*mm*em)), C = A diag(rel^2) A^T, f_hat = 1'C^-1 L / 1'C^-1 1, 2 dof, p = 0.16.
   - The shared-input covariance is handled for the six listed inputs. But the inputs are treated as independent. GUT-scale mb, ms, md and mtau share the same RG running and the same fit, so correlated errors are ignored.
   - H1 was formed post hoc after seeing N05 (the script says so). The p=0.16 is not adjusted for that.
   - A common 25% deficit at tan beta=5 is not natural for a threshold correction, which scales with tan beta. The finding's wording "one free common factor" conceals this.
   - Fix: add an RG/theory error floor and correlations; state that H1 is post hoc and tan-beta consistent only if the deficit grows with tan beta (the tan beta=10 data are not independent but should show the trend).

5. [MEDIUM] D1 stage 3: "P=4" counts only the continuous parameters, not the real freedom.
   - Evidence in experiments/D1_stage3_gcp.py: 24 models, 2 orderings, a min over 6 charged-lepton branches, and a start axis chosen at random per start. All of these are minimised over.
   - Additionally, results/D1_stage3_gcp.json shows many models with identical chi2 (e.g. 0.0133 twice, 1.6707 x3, 0.1827 x4), so there are fewer than 24 independent models.
   - The chi2<=9 "3 sigma, dof 1" threshold is therefore not meaningful. delta has sigma = 34 degrees, so effectively 4 tight observables are fitted with 4 parameters, giving an effective dof near 0.
   - The negative control is the correct calibration and it does cover the discrete freedom (see 6). The prose "4 real parameters" is fine as a continuous count but should not be read as dof=1.
   - Fix: state the effective dof ≈ 0 and quote the discrete multiplicity explicitly.

6. [LOW/MEDIUM] D1 stage 3: the negative control is valid but over-generalised.
   - Evidence: target columns [s13, s12, s23, r, delta] match D.KEYS, and the chi2 uses NuFIT NO sigmas (s13 0.00057, s12 0.0115, s23 0.015, delta 34), so the targets are tens of sigma wide. The 10/10 pass is therefore strong, and the lower bound 0.74 (0.05^(1/10)) is correct.
   - But the ranges are close to the real data (a box around it), so "fits ANY data" in FINDINGS should read "any data in this box". The control also uses NO sigmas for both orderings and 6 starts / 300 iterations. Those weaker settings bias toward fewer passes, which is the conservative direction.
   - Fix: reword the claim to the box; optionally add targets outside the box.

7. [MEDIUM] D1 stage 3: the fits are not converged and the main run's per-model chi2 is unreliable.
   - Evidence: the pole-ratio rerun changes chi2 by up to 7.3 (S4_L3'_k2: 0.30 -> 7.57; A4_L3_k3: 12.3 -> 19.2). That is only possible if Nelder-Mead with maxiter=400 on a 4-D landscape is hitting the iteration limit or the landscape is jagged.
   - The one "failed" model (12.27) is within this noise, so "23/24 pass, 1 fails" is not a robust per-model statement. The survivors that sit near 9 are also not robust.
   - Fix: polish the best 5 starts with more iterations, or report the best over both runs.

8. [LOW] D1 stage 3: the positive control is weak.
   - Evidence: "W2 refit chi2 <= chi2 at the paper's point" holds whenever the optimiser is non-defective, since the paper point is a feasible start. The real-span residual of 2e-16 is a genuine check.
   - Fix: also require recovery of the paper's tau within tolerance from random starts.

9. [LOW] D1 stage 3: the "weak structural signal" is partly circular.
   - Evidence: the clusters at delta≈208 are mostly duplicate chi2 values (0.0843/208.08 appears 3 times). delta≈208 sits at the fitted target of 212, which is part of the objective.
   - Fix: drop it, or restate it as a duplicate-corrected count.

10. [MEDIUM] N04: the family/null is a fair look-elsewhere only for what it tests.
    - I reran the null with a factor 3 / 10 / 100 / 1000 window. P(any hit) = 0.00285 / 0.00265 / 0.00215 / 0.00181, which is insensitive to the window width (good). The 207-pair count is correct (9 x 23).
    - The probability is dominated by the tau-mass error: with a relative error of 1e-3 instead of 5e-5, P(any hit) is 0.051. The "2.8 sigma" is a property of the measurement precision, not of Koide. The family is post hoc and built around Koide (self-disclosed). Many (formula, r) pairs are unreachable and many rationals are redundant.
    - "mean hits = P(>=1)" (both 0.002645) is consistent with there never being 2 hits in the null. The verdict "suggestive but not significant" is fair.
    - Fix: also report the dependence on the tau-mass error and quote the 1-hit probability for the Koide formula alone (about 8e-5), so the 33x look-elsewhere factor is visible.

11. [MEDIUM] K1.3a: the "20 random targets unreachable => grammar not too flexible" control is invalid.
    - Evidence: the targets use the real tiny errors (theta23 ± 0.0006 against targets U(0.01,0.1); theta13 ± 0.00013), so almost any target gives chi2 > 5e3 regardless of the grammar. The control cannot distinguish a rigid from a flexible grammar.
    - The quark mass ratios are also treated as exact, so the test is only about the mass hierarchy and the CKM structure. The headline result (best chi2 5224, 0/599 survivors) is robust. The "not too flexible" sentence is not supported.
    - Fix: rerun the control with inflated errors (e.g. 10% on all angles) or drop the sentence.

12. [LOW] FINDINGS vs results.
    - Every number I checked matches the JSON files: 18 cosmology-compatible survivors, frac 1.0, K22_refined chi2 7.558 at k=4.54e17 and xi0=350, N05b chi2 3.656, f=0.746.
    - The K22 text's "|dMt| 2.9 sigma, |dMh| 1.2 sigma at grid point" and the later "refined" figure refer to different points and should be labelled.
    - K22 says the SW eq.12 estimate is "consistent" with the M_P result, but it gives 9 sigma against 29 sigma. They agree on direction, not on size.
