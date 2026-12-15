# FINDINGS — compact cumulative record of meaningful results and failed approaches
(Empty until the first validated experiment. Each entry: id, claim, scope, evidence file, caveats.)

## R02 — SM anomaly / hypercharge reconstruction (exact, sympy) — 2026-12-14
Evidence: experiments/R02_anomaly.py -> results/R02_anomaly.json. Controls: SM point satisfies all 4 anomaly
eqs (=0); perturbed point violates 3 of 4 (instrument OK). Evidence maturity: 2 (controlled reproduction of known result).
Scope: ONE generation, FIXED group SU(3)xSU(2)xU(1), FIXED reps Q,uc,dc,L,ec, hypercharges real (no quantisation assumed).
Results (scale fixed by yQ=1/6; yQ=0 treated separately):
1. Anomalies only (no nuc): exactly two isolated solutions, SM (yu=-2/3, yd=1/3) and its u<->d relabelling. Discrete, no
   continuous freedom. The cubic U(1)^3 condition does the discretising.
2. + SM Yukawa invariance (Higgs doublet): unique, yH=-1/2 in convention Q uc H~ (sign is convention). Hypercharges
   fully fixed up to overall normalisation of U(1)_Y.
3. Adding a singlet nuc: one NEW CONTINUOUS parameter appears (yu free): the U(1)_Y x U(1)_{B-L} mixing direction.
   SM is the point yu=-2/3. Hence "anomaly cancellation fixes hypercharge" holds ONLY if the field content is fixed
   (no nuc) or an extra condition (yH=+-1/2, or no B-L mixing) is imposed.
4. yQ=0 branch: yL=ye=0, yu=-yd free (vector-like pure colour-isospin-blind U(1)); with Yukawas collapses to all zeros.
5. Number of generations: anomalies linear in n_g => cancellation holds for ANY n_g. Witten anomaly: 4 doublets/gen, even
   for all n_g. => anomaly cancellation does NOT derive n_g=3.
Inputs NOT derived by R02 (must be listed as independent): gauge group, rep content, chirality, Higgs doublet existence,
n_g, U(1)_Y normalisation. Not new physics: reproduces textbook result; value = calibrated instrument + explicit
accounting of what extra assumptions each statement needs.

## R01 — Independent parameter inventory, actual rank (numerical linear algebra) — 2026-12-14
Evidence: experiments/R01_inventory.py -> results/R01_inventory.json. Maturity 2 (controlled reproduction).
Method: physical parameters = (#real Lagrangian params) - rank of the flavour-group orbit tangent map, at generic points,
5 seeds, large singular-value gaps (>1e14). Controls: Y=identity gives smaller rank (18 vs 26 quark; 15 vs 18 lepton) -> sensitive.
Results (all = frozen textbook baseline, PASS):
- Quarks: 36 real Yukawa params - 26 broken generators = 10 (6 m + 3 angles + 1 CP); 1 unbroken generator = baryon number.
- Leptons + Weinberg operator (Majorana): 30 - 18 = 12 (3 charged-lepton + 3 neutrino masses, 3 angles, 3 phases = 1 Dirac + 2 Majorana); 0 unbroken.
- Leptons without nu mass: 18 - 15 = 3 charged-lepton masses; 3 unbroken (lepton flavour numbers).
- Tree-level EW: 6 observables (e, alpha, sin2thW, mW, mZ, GF) from (g, g', v): log-Jacobian rank 3 -> 3 relations.
Inventory bookkeeping: SM 19; +Majorana nu 28; +5 cosmological = 33 (matches the prompt's historical counts; count is
model-dependent). Numerical VALUES of constants deliberately NOT loaded yet (no verified source in sources/); to be sourced
with citations before any fit (R03/R05).
Meaning: the 19/28 counts are reproduced as genuine ranks, not symbol counts — the "independent input" currency for later
information accounting. Says nothing yet about whether any of the 28 can be derived.
Caveat: counts parameters of the effective Lagrangian only; excludes gauge group, field content, n_g=3, Higgs sector
choice, which are ALSO inputs (see R02).

## INFRA — A4 modular forms (experiments/modular_a4.py) — 2026-12-14
Implemented by delegated sonnet(medium) agent; VERIFIED INDEPENDENTLY by coordinator (mpmath 30 digits, numerical d ln eta/dtau,
no shared code): Y2^2+2*Y1*Y3 = 0 holds to ~1e-31 at 3 test points; q-expansion, covariance (T: diag(1,w,w^2); S: (1/3)[[-1,2,2],..])
all pass at residual <1e-15; vectorised eta version 0.26 s per 1e5 points.
ERROR CAUGHT: the coordinator's brief gave Y2,Y3 with eta'(3 tau)/eta(3 tau) as first term (written from memory) — WRONG
(constraint residual 0.32). Correct first term is eta'(tau/3)/eta(tau/3). Lesson: formulas from memory must be validated by tests;
delegating with tests found the error. Y1 formula unchanged and correct.
Note: Y1(i)=1.0225349 (numeric, own computation).

## R07a — Litim–Sannino (g,y) subsystem, positive control (experiments/R07_litim_sannino.py) — 2026-12-14
Result: interacting positive fixed point exists for all eps>0 on grid (28 points), none for eps<0 (control OK); eigenvalues real;
analytic vs finite-difference Jacobian agree to 1.3e-9; exactly ONE negative (UV-relevant) eigenvalue in the 2-coupling subsystem
at every eps>0; smallest eps=0.0154: alpha_g/eps=0.463, alpha_y/eps=0.213 (LO 0.4561, 0.2105 -> consistent with 0.4561+0.78 eps).
So a 2-d (g,y) space has a 1-d UV critical surface: coupling reduction mechanism REPRODUCED (maturity 2, conditional).
CAVEATS (important): beta functions are from coordinator's memory of arXiv:1406.2337, NOT source-verified; only weakly checked
via LO numbers 0.4561/0.2105. alpha_h (quartic) excluded because its beta coefficients are not reliably known. epsilon, Nc, Nf
remain INPUTS. This is a control; it says nothing about our universe. Source verification of beta functions: TODO (needs paper text).
R07a control (iii) added post-run (computed from saved results, spec item was in the frozen list): relevant eigenvalue ~ eps^1.96 (≈eps^2),
irrelevant ~ eps^1.1 (≈eps^1): slow gauge direction, fast Yukawa direction, as expected for the LS structure. PASS.

## DATA — sources/data_neutrino_leptons.json — 2026-12-14
Collected by delegated haiku(high) agent; coordinator spot-checked against the paper text (pdftotext of arXiv:2410.05380v2):
sin2th13 0.02195/0.02215, dm21 7.49, dm3l +2.513, dCP 212 all present verbatim -> provenance OK for those. NuFIT = release 6.0 (not
the nu-fit.org site, which was unreachable). Planck Sum m<0.12 eV (95%, with BAO) from arXiv:1807.06209 abstract (dataset combination
detail not captured -> treat as indicative). PDG 2026 charged-lepton masses present (m_tau 1776.93±0.09 MeV).
Default dataset for R03: IC24 (with SK atm), normal ordering. Unchecked by coordinator: PDG rows, IO values, 3sigma ranges.

## R07 (a+b) source verification + 4-coupling result — 2026-12-14
Source: sources/litim_sannino_betas.md, extracted from arXiv:1406.2337 by haiku(high) (pdftotext + page renders for epsilon glyphs).
- beta_g, beta_y used in R07a are IDENTICAL to paper eq (23). R07a docstring said eps = Nf/Nc - 11/3: WRONG label; paper eq (19) has
  eps = Nf/Nc - 11/2 (code was always consistent with 11/2). Corrected here.
- Numerics vs paper closed forms: alpha_g*, alpha_y* (eq 25) agree to 8 digits; theta_1, theta_2 series (eq 29) agree at eps=0.0154
  (theta_1 -1.413e-4 vs -1.414e-4; theta_2 0.04415 vs 0.04415).
- R07b (experiments/R07b_ls_four_couplings.py): full (g,y,h,v) one-loop-quartic system, eqs (23),(32),(33). Stable fixed point
  (alpha_h>0, alpha_v1) has EXACTLY 1 negative eigenvalue and 3 positive: 4-d coupling space -> 1-d UV critical surface (the reduction
  mechanism, REPRODUCED and source-verified; maturity 2). alpha_h*/eps=0.1998, alpha_v1*/eps=-0.1373, alpha_v2*/eps=-0.8723 (<0.1% vs paper),
  theta_1/eps^2=-0.6075 (paper -0.608), theta_2 0.3%, theta_3 0.09%. The alpha_v2 FP has 2 negative eigenvalues but violates potential stability
  (alpha_v+alpha_h<0) -> not physical.
- Bug disclosed: first R07b run mis-indexed theta_2 (7.5% error from picking the 4th exponent); fixed by nearest-eigenvalue matching;
  pass threshold (3%) was frozen beforehand and unchanged.
What this does NOT show: that our universe sits on such a surface. eps, Nc, Nf, field content remain inputs; no SM-like content; the model
is a positive control for the mechanism "UV fixed point reduces couplings", relevant to branch B04/B02.

## R03a — Feruglio A4 pure-Weinberg model (Example 1, tau only): FALSIFIED against NuFIT 6.0 — 2026-12-14
Evidence: experiments/R03a_weinberg_tau.py -> results/R03a_weinberg_tau.json. Spec frozen in experiments/R03_spec.md (Amendment 1) before any fit.
Stage 1 (calibration {r, s12^2, s13^2}, normal ordering): global minimum chi2 = 1722 (pass threshold 9) over the whole fundamental
domain (grid 301x241, 6 row permutations, Nelder-Mead polish), extended check to Im tau <= 12: same 1722. Best point sits on the domain
boundary: tau=0.5+2.64i, perm (2,0,1): r=0.0309 (ok), s12^2=0.488 (data 0.308), s13^2=0.00025 (data 0.0222). Among normal-ordered points
the minimum s13^2 is 0.47 for perm (0,1,2) — i.e. structurally wrong, not a tuning problem. Validation (s23^2) and reserved (delta_CP,
Sum m) deliberately NOT evaluated (staged rule).
Instrument checks: (i) agent's a4_lepton_model.py reproduces paper Example 1 benchmark (s12^2 .295, s13^2 .0447, s23^2 .651) AND the
coordinator reproduced it independently (mpmath Y, eigenvectors of m^dag m, no shared code): s12^2 0.29497, s13^2 0.04468, s23^2 0.6511
with rows 2<->3 swapped; at that point ordering is inverted. (ii) Matched-trial random control (random complex Y-triplets, same # of
evaluations): min chi2 median 102 (range 27-391) — the modular structure is MORE rigid than random flexible structure and is worse.
Conclusion (scope: ONE model — A4, weight-2 Weinberg, charged leptons diagonal as implemented, canonical-normalisation caveat from agent):
CANDIDATE_FALSIFIED. Not a new discovery: consistent with the paper's own benchmark failing NuFIT. Closes sub-branch C02/A4-Weinberg.
Multiplicity: 1 model, 6 discrete permutations; the failure is robust to that. Caveat: S4/A5 and the see-saw (Example 3) are NOT excluded.

## INFRA/A07 — information accounting module (experiments/accounting.py) + R03a accounting — 2026-12-14
Declared two-part code (see docstring): baseline = free parameters at experimental resolution; model = structure menu + Fisher-width parameter
bits + Gaussian code of predicted observables. Bug found+fixed: parameter cost went negative when Fisher width > prior range (now clipped at 0).
R03a (calibration observables only): information gain = -1237 bits (range -1228..-1248 under 0.1x..10x structure-menu sizes): the A4-Weinberg
candidate is WORSE than the free-parameter baseline by >1200 bits, dominated by z(s13^2)=-38 and z(s12^2)=+15.6 — insensitive to encoding choices.
Limitation: baseline range choices (r on linear [0,1] etc.) are declared, crude; only the sign/magnitude of this gross failure is meaningful.

## R02c — constraints on n_g beyond anomalies (experiments/R02c_ngen_constraints.py) — 2026-12-14
Baseline one-loop b_i reproduced (41/10, -19/6, -7). Assumptions A1 (SU(2),SU(3) asymptotically free; NOT an observational requirement)
and A2 (CP violation needs CKM phase: n_g>=3, minimal flavour) bracket n_g to {3,4,5} for n_H=1 (SU(2) AF: n_g<43/8; SU(3): n_g<33/4);
n_H=4 gives {3,4}. => n_g=3 is NOT singled out by consistency alone; 4 and 5 are only excluded by data (e.g. Z width/N_eff, not loaded here).
Maturity 2 (exact reproduction + explicit assumption accounting). Strengthens R02 conclusion: n_g remains an independent input (log2 ~1.6 bits menu
if bracket is accepted).

## R08F — FOUNDATION (Higgs criticality at M_Pl) vs measured Mt, Mh — 2026-12-14  [INSTRUMENT-LIMITED, see below]
Evidence: experiments/R08F_foundation_higgs_criticality.py -> results/R08F_foundation.json; equations/inputs from sources/sm_rge.md
(haiku extraction of arXiv:1307.3536 App. B + eqs 55-61; coordinator spot-read). Spec frozen before the run.
Step 0 (instrument) PASS: central inputs -> g1,g2,g3,yt at M_Pl within 0.03%-0.19% of paper eqs 61a-d; lambda(M_Pl) = -0.01508 vs paper -0.0143
(diff 0.0008, budget 0.003); lambda zero at 4.8e9 GeV (paper ~1e10), beta_lambda zero at 2.7e17 GeV (paper 1e17-1e18); RK4 vs DOP853 4.6e-15.
Also: one-loop only gives lambda(M_Pl)=-0.0337 (loop effect large). Declared approximations: yb=ytau=0; 3-loop terms omitted.
FROZEN verdict: two conditions lambda(M_Pl)=0 & beta_lambda(M_Pl)=0 solve at (Mt*,Mh*)=(174.27, 132.07) GeV = (+1.1 sigma, +28.8 sigma) from data;
reduced M_Pl: (172.70, 128.72) => Mh 14.9 sigma. => formal FOUNDATION_pass=False.
POST-HOC CHALLENGE (not in frozen spec; disclosed): adding a constant shift delta_beta to the beta_lambda condition (mimicking omitted 3-loop
terms) moves Mh* from 132.1 (0) to 127.0 (+1e-4) to 114.9 (+3e-4): the solution is HYPERSENSITIVE to beta_lambda at 1e-4 level, i.e. the SAME size as
beta_lambda(M_Pl)=1.9e-4 itself and as the omitted 3-loop contribution. Therefore the 29-sigma figure is NOT a robust falsification.
Robust parts: (a) lambda(M_Pl)=0 alone (Mh=125.15) needs Mt*=170.99 GeV = -2.9 sigma from 173.34 (agrees with paper: Mt<171.53±0.42, and Paper B 'Mt<=171');
beta_lambda there = 1.3e-4 (small, not zero). (b) At the measured central values beta_lambda=0 at ~2.7e17 GeV, lambda=0 at ~5e9: the two zeros are far apart
=> exact simultaneous criticality at one scale requires Mt ~171 GeV, ~2.9 sigma low.
Classification of the FOUNDATION branch right now: NOT FALSIFIED, NOT SUPPORTED — disfavoured at ~3 sigma in Mt by the single condition;
the two-condition verdict is UNDERDETERMINED at 2-loop precision. Next: 3-loop terms (sources/sm_rge_3loop.md, haiku transcribing) + yb,ytau.
Maturity of B08: 2 (reproduction); priority stays 5.5 (optional branch).

## R08F2 — FOUNDATION redone with 3-loop RGEs (+4-loop QCD, yb, ytau) — 2026-12-14  [SUPERSEDES the "instrument-limited" reading of R08F]
Evidence: experiments/R08F2_foundation_3loop.py, results/R08F2_foundation_3loop.json; equations parsed AUTOMATICALLY (experiments/sm_rge_parsed.py) from
sources/sm_rge_3loop.md (haiku transcription of 1307.3536 App. B, self-reported verified twice, 0 UNSURE). Cross-check: parsed 2-loop RGEs equal my hand-coded
2-loop RGEs (typed from an INDEPENDENT earlier haiku transcription, sm_rge.md) to 5e-15 relative => two independent transcriptions agree.
Instrument (frozen tolerances, unchanged): g1,g2,g3,yt at M_Pl within 0.02%, lambda(M_Pl) = -0.014358 vs paper -0.0143 (diff 6e-5; 2-loop was -0.01509; 1-loop -0.0337).
Loop convergence of beta_lambda(M_Pl): 1-loop 2.153e-4, 2-loop 1.883e-4, 3-loop 1.865e-4 => 3-loop shift only 1.8e-6.
yb,ytau (not in source; tree-level estimates declared) vary x0.5..x1.5: lambda(M_Pl) changes 1e-5, beta 3e-6 — irrelevant.
Result: lambda(M_Pl)=0 & beta_lambda(M_Pl)=0 (M_Pl=1.2e19) solve at (Mt*,Mh*)=(174.41,132.13): (+1.3, +29.1) sigma from data. With a +-5e-5 shift of beta (proxy for
4-loop+ uncertainty, itself ~30x larger than the actual 3-loop shift) Mh* in [129.7, 134.4]: 19-39 sigma. Reduced Planck mass 2.435e18: (172.84,128.78): Mh +15.1 sigma.
=> RESOLUTION of the R08F worry: the hypersensitivity (a shift of beta by +1.3e-4 would restore agreement) is real but the omitted 3-loop term is ~70x smaller than
that, so the falsification is perturbatively robust. frozen criterion foundation_pass=False.
Single condition lambda(M_Pl)=0 (Mh=125.15): Mt*=171.11 GeV = -2.7 sigma (matches paper's Mt<171.5); beta_lambda there = 1.36e-4 != 0.
CLASSIFICATION: B08/FOUNDATION in its exact SM-only form (both conditions at a Planck-scale M_Pl, 3-loop SM running, measured Mt,Mh) = CANDIDATE_FALSIFIED (>=15 sigma in Mh).
NOT excluded: (a) criticality at a different scale (paper B: Mt=171.0, Mh=125 gives both zero at 3e17 GeV; needs Mt 2.7-sigma low); (b) BSM thresholds
contributing delta beta_lambda(M_Pl) ~ +1.3e-4 (e.g. new states between EW scale and M_Pl); (c) non-exact (dynamical) criticality. Reopen only with such a mechanism that gives a
NEW testable prediction (same rule as H0). Not new physics: confirms literature statement that SM vacuum is metastable/near-critical, quantifies the exact-FOUNDATION miss.

## R05a — SM gauge-coupling unification (3-loop RG + Monte Carlo) — 2026-12-14
Evidence: experiments/R05a_gauge_unification.py -> results/R05a_gauge_unification.json. Spec frozen before the run.
Result: SM-only, 3-loop: minimum fractional spread U_min = 3.74% (at ~1.8e14 GeV); MC over (Mt, alpha3, MW) gives 3.74% ± 0.05% => the miss is ~70x the input uncertainty.
Pairwise crossings: g1=g2 at 1.2e13, g1=g3 at 1.8e14, g2=g3 at 3.0e16 GeV (spread of 3.3 decades) — no common point. FROZEN pass criterion (U_min<1%) FAILED.
Positive control (instrument): MSSM-like 1-loop slopes b=(33/5,1,-3) above 1 TeV, same code path: U_min = 0.50% at 1.5e16 GeV (textbook-consistent) — OK.
Control (i) formal FAIL: the frozen threshold 'one-loop SM U_min > 5%' was mis-calibrated; actual one-loop SM U_min = 4.25% (crossings 1.1e13, 2.6e14, 9.6e16: also not meeting).
Qualitative inherited statement (one-loop SM couplings do not meet) holds; threshold NOT changed post hoc; no conclusion depends on it. Lesson: calibrate control thresholds against a
reference calculation BEFORE freezing.
Conclusion (scope: SM field content, measured inputs, perturbative RG to 1e19 GeV, no thresholds): CANDIDATE_FALSIFIED for 'g1=g2=g3 at one scale' (affects GUT C06 and the
spectral-action boundary condition D02 in SM-only form). Not excluded: extra states modifying running (MSSM-like content works at 0.5% — but at the price of NEW inputs:
superpartner content, threshold scale, 1 more structural assumption; counted in information accounting), non-unified boundary conditions.
Value: closes a branch cheaply; reuses verified machinery (maturity 2 control, 3 for the falsification within declared scope).

## R03b — A4 modular SEE-SAW (Example 3) fit (delegated to sonnet, medium) — 2026-12-14
Evidence: experiments/R03b_seesaw_fit.py -> results/R03b_seesaw.json (spec given to the agent frozen, agent reported no alteration). Coordinator re-evaluated the best NO point
with a4_lepton_model.observables: r=0.029805, s12^2=0.3080, s13^2=0.02215, s23^2=0.4700, me/mmu, mmu/mtau exact; Sum m_nu=0.2435 eV (own scaling) -> agent's numbers CONFIRMED.
- 4 real parameters (Re/Im tau, Re/Im g2/g1) fit the 4 calibration observables to chi2~1e-26 (NO), permutations 012 and 210 (6 perms x 2 orderings = 12 discrete options;
  multiplicity counted). Charged-lepton ratios fixed per tau by (alpha/gamma, beta/gamma): 6-fold degenerate root, smallest-|ln| branch chosen (discrete choice, counted).
- 14 NO solution clusters (4 classes mod CP mirror tau->-tau*, g2->-g2*). Only delta_CP is held out: 65, 85, 119, 241, 275, 295 deg across clusters vs data 212±34 => NOT a sharp
  prediction (241 deg within 1 sigma, 119 deg disfavoured). Majorana a31/pi ~1.0.
- Predictive power: 4 params for 4 observables (Jacobian rank 4, singular values 6486/731/190/3.2): chi2=0 by construction; effective predictive content = delta_CP set of discrete values + masses.
- Agent-found solutions all have m_lightest>=0.076 eV and Sum m_nu in [0.244,0.505] eV (quasi-degenerate) — above Planck 0.12 eV (indicative bound, abstract-only provenance).
  COORDINATOR CHALLENGE 1 (R03b_challenge_sum_mnu.py, 4e6 neutrino-sector samples; the spectrum depends only on (tau, g2/g1)): with NO and r within 3 sigma, 94% of points have Sum<0.12 eV
  (minimum 0.0583 eV = hierarchical NO). So large Sum m_nu is NOT structural from r alone: the tension (if any) arises only when angles/charged leptons are included — and the agent's
  300-start search may be incomplete. => cannot claim cosmological falsification from the agent's clusters alone. CHALLENGE 2 (polish of low-Sum starts on the full chi2) running.
Accounting-level conclusion so far: R03b = CONDITIONAL_MECHANISM without independent prediction power (4 params / 4 obs); information gain not positive: 3 extra discrete structure choices
(group, weights, rep assignment) + 4 continuous parameters to describe 4 numbers.
R03b CHALLENGE 2 (experiments/R03b_challenge_lowsum_polish.py; frozen: structural claim fails if ANY exact fit has Sum<0.12): 2400 starts with NO, correct r and Sum<0.12 (neutrino sector
only) polished on the full 4-observable chi2 (agent's LM, all 6 perms): 351 exact solutions (chi2<4), ALL with Sum m_nu >= 0.2435 eV (values 0.2435 [perm 012, 347 hits] and 0.499 [perm 210]);
none below 0.12. Combined with the agent's own 14 clusters (Sum 0.244-0.505): two independent searches agree. Result: within the A4 see-saw (Example 3, this implementation, NO),
exact fits of (r,s12^2,s13^2,s23^2) are found ONLY in a quasi-degenerate region (m_lightest>=0.076 eV, Sum>=0.2435 eV), although the neutrino sector ALONE can reach Sum=0.058 eV. 
Verdict (scope: this model, NO ordering, Planck Sum<0.12 eV used as indicative bound with abstract-only provenance; search-based, not a proof of non-existence):
CANDIDATE disfavoured — tension with cosmology (2x the bound). IO branch: delta in {72,106,254,288}, Sum 0.26 eV also above bound. Upgrades the earlier 'conditional' note.
Caveat: Planck bound is LCDM-dependent; KATRIN-type direct limits (not loaded) allow Sum up to ~1.3 eV. Treat cosmology-based verdict as conditional on LCDM.

## INFRA — S4 modular forms, weight 2 (experiments/modular_s4.py) — 2026-12-14
Delegated to sonnet(medium); header copies paper (arXiv:1806.11040) eqs 14-23, A.4-A.6, B.1-B.5, C.2. All covariance tests (doublet + triplet 3', T and S, 5 tau) pass to ~1e-16 with the paper's matrices;
two evaluation methods agree 4e-16 (but both derive from the paper's definition (19), so not fully independent). Agent-reported DISCREPANCY: the paper's constraints (C.2) fail as printed by a
constant factor (4/9, -2/3); hold to 1e-15 if triplet rescaled by kappa=-3/2 => (C.2) inconsistent with the normalisation of eqs 22/B.x (paper typo/convention). Not verified by the coordinator beyond
reading the agent report; modular covariance (independent of C.2) is what the later fits rely on.
Coordinator check: the 5 forms are linearly independent (singular-value rank 5 over 40 random tau; smallest 2e-3 relative), consistent with dim M_2(Gamma(4)) = 5.

## G04 v1 — spectral dimension of graph generators: INVALID instrument — 2026-12-14
experiments/G04_spectral_dimension.py (N=1500): frozen positive control FAILED (RGG d=2 -> 2.99 vs 2±0.5 ok-ish; d=3 -> 3.57 vs 3±0.5 FAIL; control_pass=False). By the validity gate, NO conclusion about ER/BA/regular
rules (which gave 3.85/3.99/3.88 with span ~2.6) is admissible; those values were nevertheless SEEN before v2 was designed (declared in the v2 docstring). Cause: N too small (finite size, window).

## G04 v2b — spectral dimension of graph generators (N=8000, Hutchinson) — 2026-12-14
experiments/G04v2b_spectral_dimension.py -> results/G04v2b_spectral_dimension.json. History: v1 control failed (invalid); v2 (N=20000) killed for cost, no results; v2b = same criteria as v2, smaller N/probes/seeds.
Positive control PASS: random geometric graphs d=2,3,4 give median d_s 1.85, 3.20, 4.25 (tolerances 0.4,0.4,0.7). Rules without built-in dimension: Erdos-Renyi (k=6), Barabasi-Albert (m=3), random 6-regular:
EMPTY window (return probability leaves [0.0125,0.05] without a power-law regime: expander-like, effectively infinite dimension); Watts-Strogatz (p=0.01): d_s=1.32 (ring-like). No rule gives a flat plateau in [3.5,4.5].
Conclusion (scope: THIS list of 4 non-geometric rules, 1 seed, N=8000): hypothesis H 'dimension is an INPUT of graph generators, not an output' SUPPORTED; consistent with the literature that d=4 in causal-set/CDT-type approaches requires
tuning or built-in geometry. Caveats: tiny rule list, single seed, finite size; v1 non-geometric values were seen before v2 was designed (declared); an empty window is not a proof of infinite dimension.
Information accounting implication: spacetime dimension stays an independent input (~log2(menu of d) bits) in this class; it does NOT reduce the input inventory. Branch G04 priority lowered (6.0).

## R03b information accounting (experiments/R03b_accounting.py) — 2026-12-14 (order-of-magnitude, declared approximations)
Baseline (4 observables free at experimental resolution): 30.3 bits. A4 see-saw: 4 continuous parameters (Fisher widths 1.5e-4, 1.4e-3, 5.3e-3, 0.31 from the saved Jacobian) = 35.4 bits at range 2,
+ structure menus (group x weights/reps x 12 discrete options x 6 roots) = 15.1 bits => central information gain = -20.3 bits. Over a 3x3 sensitivity grid (param range 0.2..20, menu x0.1..x10):
gain in [-46.9, +5.6] bits, positive in 1 of 9 corners (smallest ranges and smallest menus simultaneously). => NO robust compression: the model does not describe the 4 neutrino numbers more compactly than
listing them; consistent with '4 parameters for 4 observables'. A positive gain would need predictive content (held-out observables), which this model lacks except a multi-valued delta_CP.

## R03c — S4 modular minimal lepton models (Penedo–Petcov 1806.11040), delegated to sonnet(medium) — 2026-12-14
Evidence: experiments/R03c_s4_models.py -> results/R03c_s4.json. Protocol frozen in the brief (calibration = first min(P,4) of s13^2, r, s12^2, s23^2; rest held out). Coordinator read the saved JSON (not re-run).
Instrument evidence: paper's benchmark (eq 38) reproduced with the eta-based forms WITHOUT rescaling (kappa=1): s12^2 .278, s13^2 .0212, s23^2 .480, delta 247.3 deg (paper 246.6); with kappa=-3/2 it breaks (s13^2 .62) => the
(C.2) mismatch found in modular_s4.py is a normalisation typo of (C.2) only; observable extraction error 4e-14; charged-lepton ratios solved to 3e-9.
- Model I (k_L=1, Weinberg, P=2 = tau only): calibration exact (chi2~1e-28) but all 60 clusters fail held-out (s12^2~0.50 vs 0.308; s23^2 0.0001-0.84; Sum m 0.115-0.129 eV) => FALSIFIED, consistent with the paper's own statement.
  Random-Y control fraction: 2.4e-3 (S4) vs 9.0e-4 (random): ratio 2.6 only.
- Model II (k_L=2, Weinberg, P=6: tau + 2 coupling ratios): Jacobian rank 5 onto (r,s12^2,s13^2,s23^2,delta) => ALL five dimensionless observables can be matched; the 'held-out' delta is therefore not predicted: identity-permutation NO clusters
  span delta 52-290 deg; Sum m 0.06-0.12 eV (e.g. best: delta=193.7, Sum=0.069 eV, m_light=7.1 meV). Formal frozen criterion ('some cluster within 3 sigma on all held-out') is PASSED, but that criterion is trivial for a model with
  P >= number of observables. Random-structure control: 1 hit (S4) vs 3 hits (random) in 600k samples => NO demonstrated advantage of the modular structure.
PROTOCOL FLAW (coordinator's, disclosed): the pass rule must also require P < number of dimensionless observables (genuine held-out content) — not met by Model II. Not rewritten post hoc; Model II is classified by what it actually shows.
Classification: Model I CANDIDATE_FALSIFIED (2-param, tau-only; 3rd tau-only modular model falsified after A4 Weinberg). Model II CONDITIONAL_MECHANISM — compatible with data, cosmology (Sum<0.12 eV) and with a Sum m_nu of 0.06-0.12 eV, but
without predictive power: 6 parameters (+ group/weights/rep/discrete-root choices) for 5 observables; accounting gain expected <= 0 (not computed). Prospective content: Sum m_nu in [0.06,0.12] eV and m_bb — testable by cosmology/0nubb (not extracted per cluster).
Caveats from agent: IO target approximate; only 'one weight dominant' charged-lepton root branches; 659 clusters mostly an artifact of a 2-D flat valley.

## Prospective-style single-point values (illustrative, NOT cluster spreads; coordinator recomputation) — 2026-12-14
m_bb = |m1 c12^2 c13^2 + m2 s12^2 c13^2 e^{i a21} + m3 s13^2 e^{i(a31-2 delta)}| (PDG convention; phase conventions of the agents' a21,a31 assumed equal — unverified):
- R03b A4 see-saw best NO point: m_bb = 0.0755 eV (Sum 0.2435 eV, quasi-degenerate).
- R03c S4 Model II best identity-perm NO point: m_bb = 0.0034 eV (Sum 0.0689 eV — coordinator recomputation from m_light and the splittings matches the agent's 0.0689).
These are single solutions inside large degenerate solution sets; they are not predictions of the models. Retrospective only (data used in calibration).

## SOURCES — cosmological Sum m_nu bounds (sources/cosmo_sum_mnu.md, haiku extraction; DESI DR2 number re-checked by coordinator in the paper text) — 2026-12-14
Planck 2018 Table 4: Sum<0.120 eV (TT,TE,EE+lowE+lensing+BAO), <0.257 eV (TT,TE,EE+lowE) [agent only; coordinator grep of the Planck PDF did not print the row — treat as agent-verified, not coordinator-verified].
DESI DR2 (2503.14738): <0.064 eV (LCDM, m_nu>0 prior; coordinator confirmed line 266 + table 'DESI BAO+CMB <0.0642'), <0.16 eV (w0wa). DESI DR1: <0.072 eV (m>0), <0.113 eV with floor 0.059. KATRIN: m(nu_e)<0.45 eV (90%).
Agent flag: DR2 gives 0.077 vs 0.078 for another combination in different places of the paper (internal inconsistency in the source, immaterial here).
CONSEQUENCES (model-dependent: LCDM vs w0wa): 
- R03b A4 see-saw (all exact fits Sum>=0.2435 eV): excluded by ALL cosmological bounds above, including w0wa (0.16) and Planck+BAO (0.12); only the direct KATRIN bound (0.45, on m_nu_e, ~Sum/3 scale) is not violated. => disfavoured robustly w.r.t. cosmology; (unchanged caveat: search-based).
- R03c S4 Model II (Sum 0.06-0.12 eV; best point 0.0689): compatible with Planck+BAO (0.12) and w0wa (0.16), but in tension with the DESI LCDM bound (0.064 eV): only the lowest-Sum fraction (0.059-0.064 eV, i.e. nearly hierarchical lightest mass <~ 3 meV) survives. Fraction of clusters in that window not computed.

## R02d — dimension of the anomaly-free abelian charge space vs Yukawa texture (exact, sympy) — 2026-12-14
Evidence: experiments/R02d_family_u1.py -> results/R02d_family_u1.json. Spec frozen before the run (hypothesis: 2 for generic, 4 for diagonal).
Result: generic (all Yukawa entries allowed, 3 gen + 3 nuc, no Majorana mass): linear-constraint nullspace dimension 2 = {Y, B-L}; the quadratic (Y U1'^2) and cubic (U1'^3) anomalies vanish IDENTICALLY on it — PASS for this entry.
Diagonal Yukawas (no CKM/PMNS mixing): dimension 6 — FAIL of my frozen prediction (4). Reason (found after the run, not used to change the criterion): I forgot that with diagonal quark Yukawas the three quark-flavour numbers B_i are separately
conserved; counting Y + 3 B_i + 3 L_i = 7 charges minus the single SU(2)^2 linear condition gives 6, and quad/cubic vanish identically there too.
Meaning: (i) anomaly cancellation alone removes only ONE linear combination (SU(2)^2) from the 7 flavour-abelian charges; (ii) the observed non-zero CKM and PMNS mixing (generic textures) leave only {Y, B-L} => gauged abelian flavour symmetries
of this field content are excluded by the existence of mixing — the texture, not anomaly cancellation, is what restricts symmetries. Scope: exact for this field content; with generic Majorana M_R, B-L is also broken (not tested).
Maturity 2 (exact computation, textbook-consistent after correction). Reward modest (mostly known).

## R03c-challenge — Sum m_nu distribution of S4 Model II (neutrino sector only) — 2026-12-14
experiments/R03c_challenge_sum_mnu.py -> results/R03c_challenge_sum_mnu.json (2.4e6 samples from R03c's sampler; 24540 have NO ordering and r within 3 sigma). Frozen prediction: fraction below the DESI-LCDM bound 0.064 eV < 50% (tension). HOLDS.
Fractions of those points: Sum < 0.064 eV: 2.5%; < 0.12 eV (Planck+BAO): 60%; < 0.16 eV (DESI-w0wa): 79%; minimum Sum = 0.0586 eV (=oscillation floor); percentiles 1/10/50/90 = 0.062/0.074/0.113/0.244 eV.
Reading: Model II is NOT structurally quasi-degenerate (unlike the A4 see-saw): it accommodates Planck+BAO and w0wa, but only ~2.5% of its r-compatible parameter space survives DESI-LCDM. This is a neutrino-sector-only
fraction (angles/charged leptons not imposed), i.e. an upper bound on viable fraction of parameter space in a flat sampling measure (measure-dependent: log-uniform u,v in [10^-1.5,10^1.5], tau density of R03c's sampler).
VERIFICATION UPDATE (coordinator, pdftotext of arXiv:1807.06209v4, line 3384 of the extracted text): the Sum m_nu row reads '< 0.537, < 0.257, < 0.241, < 0.120' (columns of the table; the last = with BAO), confirming the agent's 0.257 (TT,TE,EE+lowE) and
0.120 eV (with BAO). The earlier caveat 'agent-only' for the Planck numbers is lifted; the exact column-to-dataset mapping was taken from the agent's quote (not re-derived).

## R05b — retrospective alpha3 prediction from MSSM-like 1-loop running (SM 3-loop below M_S) — 2026-12-14
experiments/R05b_mssm_alpha3_prediction.py -> results/R05b_mssm_alpha3.json. Spec frozen before the run: pass if |alpha3_pred/alpha3_meas - 1| < 3 sigma_input (=1.8%) at M_S=1 TeV.
Result: MSSM-like content, alpha1=alpha2 fixes M_G=1.1e16 GeV, alpha_G^-1=26.0; implied alpha3^-1(M_S)=11.68 vs measured-evolved 11.24: -3.75% (6.4 sigma_input) => FROZEN PASS CRITERION FAILED. Sensitivity: M_S 0.5/1/3/10 TeV -> -3.0/-3.75/-4.8/-5.7%
(worse for heavier superpartners). SM-only control (same procedure): -32.6% (clearly fails; consistent with R05a).
Reading: MSSM-like content brings the SM miss from 33% to ~3-4%, but a 'prediction' at the 1-2% level is NOT reached with this mixed-order, threshold-free treatment. Known threshold corrections at M_S and M_G are of the size of the residual (a few %), NOT modelled -> 
the real-MSSM claim is inconclusive here, but this experiment gives no support for 'accurate retrospective alpha3 prediction'. Cost side: the MSSM-like route adds field content + M_S (+ threshold sector) to remove 1 relation: information accounting not favourable unless
the threshold spectrum is independently predicted. Together with R05a: GUT/spectral boundary condition g1=g2=g3 is not supported in SM-only form and only conditionally (large added structure) in MSSM-like form.

## D2 — objective reward (scoring.py + build_records.py) — 2026-12-14, phase 2
Rewards are now computed by script from MEASURED record fields (results/records.jsonl, derived from results/*.json where possible; declared constants marked in 'note'). Weights from the master prompt; component definitions fixed in scoring.py docstring.
First scores: falsifications with byte reproduction score ~0.45 (R03a, R08F2, R05a); R03c Model I 0.32; reproductions ~0.10; R03c Model II -0.03 and G04v2b -0.02 (cost with no measured benefit). This replaces my hand-entered 0.12-0.39 numbers.
Caveats: z_miss for R03c_I (15.6) and some cpu_seconds are declared constants from agent summaries, not re-measured; pred_skill/gain_bits/dchi2_hyp are zero where not yet measured, so the score under-rewards untested predictive content by construction.

## D1 step 1 — census generator + R03c swap check — 2026-12-14
experiments/census_modular.py (sonnet) -> results/census_generator.json (moved from experiments/results by me; script writes a CWD-relative path). 44/46 internal checks pass; runtime 2.5 s.
Census of Weinberg-operator lepton models (3-dim L irrep, kL in {1,2,3}, singlet e^c, kE 0..4): A4 148 models, S4 38 (after merging identical e^c row spaces and dropping rank-deficient M_e). P_net (dimensionless real parameters: 2 tau + (n_nu-1) + sum(n_i-1)):
 P_net=2: 17 A4 / 2 S4; P_net=4: 18 / 6; P_net>=5: rest. Only 43 models have P_net<=4 (<5 observables). Dimension of form spaces and irrep relations verified numerically (agent report).
Validation: Feruglio Ex.1 reproduced (M_nu = 0.5 * verified a4_lepton_model, residual 4e-16); Penedo-Petcov Model II (n_nu=3, 3 structures span identical space) and Model I field content found in the enumeration.
DISCREPANCY found by the agent: R03c Mnu_I (paper eq.31 as transcribed) equals the covariant matrix with Y1<->Y2 swapped. My independent check (R03c_swapcheck.py, same seeds): original and swapped both fit calibration (s13,r) to chi2~1e-28, held-out s12^2 = 0.496 (orig) / 0.504 (swap) vs 0.308±0.012 => the Model I falsification
STANDS under both conventions (swap changes s23: 0.084 -> 1.000, also far from 0.57). The transcription issue does not alter the verdict, but R03c Model I numbers beyond s12 are convention dependent.
Not yet done: fitting the 43 P_net<=4 models (needs generalised-CP real-coupling basis; agent notes its RREF basis is NOT a gCP basis, so 'P_net' counts coupling reality only nominally -> the census currently overstates how few parameters are free if couplings are complex).

## N01 — do measured constants prefer 'simple' forms (p/q * pi^a * sqrt(r), also x^2, 1/x)? — 2026-12-14 (owner idea)
experiments/N01_simple_forms.py -> results/N01_simple_forms.json. Spec frozen before run (grammar, cost in bits, 3 sigma window, look-elsewhere null by log-uniform shifting each target by up to factor 2, same window; support only if P(N>=obs)<0.01 at C=12).
Result: observed hits 5/10 (C=8), 7/10 (C=12), 7/10 (C=16) vs null expectation 5.6 / 6.5 / 6.8; P(N>=obs) = 1.0 / 0.54 / 0.77 => NOT SUPPORTED. All hits are on LOW-precision targets (s12, s13, s23, r, alpha_s, sin^2thW, m_tau/m_mu), where the grammar covers almost every window (p_null ~ 1).
The three high-precision targets (alpha^-1, m_mu/m_e, m_p/m_e: relative precision 1e-10..1e-8) have NO hit at any cost <=16 bits; the famous 6*pi^5 vs m_p/m_e is off by 1.9e-5 relative, i.e. ~600,000 sigma => a coincidence, not a formula.
Limits: my grammar is one choice (no logs/exponentials/Euler constants/squares of sums); precision values typed from memory; a richer grammar raises the null hit rate too. Conclusion: with this method, 'simple-number' patterns in the constants are indistinguishable from chance; they are only meaningful when
a mechanism predicts them (e.g. modular forms, group-theory ratios) — which is what the census tests (e.g. sin^2 theta values like 1/3, 1/2 from tri-bimaximal/golden-ratio mixing are the mechanism-motivated version of this idea).

## D1 stage 1 — exhaustive fit of the 19 tau-only census models (A4 17, S4 2; P_net_complex=2) — 2026-12-14
experiments/D1_stage1_fit.py (sonnet) -> results/D1_stage1.json; frozen pass criterion chi2<=14.2 (5 obs - 2 params, 3 sigma). Coordinator verified from the JSON: 38 (model,ordering) records, minimum chi2 = 274.0 (two S4 models); A4 models NO chi2 ~2500-2860.
SURVIVORS: 0 of 19. Controls (agent-reported, not re-run by me): solver reproduces verified a4_lepton_model charged-lepton unitary (72 roots, 4.8e-14); positive mock recovery 6/6 (one S4 smoke case reached only 7e-4 at Im tau~2.5 where forms are flat); negative control: only 2.5% of 200 random targets are fitted by any model (median best chi2 322).
Reading: for the declared sub-grammar (A4/S4, 3-dim L, kL in 1..3, singlet e^c, Weinberg operator, couplings reduce to tau only) the verdict is SEARCH_SPACE_EXHAUSTED: no survivors. Scope limits: only 19 of 186 models; the 24 models with n_nu=3 need a generalised-CP basis (not yet built; census basis is RREF), e^c singlets only,
S4 doublet/triplet e^c and A5/larger groups not enumerated, Majorana see-saw not covered. Unexamined doubts of the agent: IO chi2 up to 1.27e6; polish bounds slightly inside |tau|<1; no Nelder-Mead polish.

## N02 — Koide relation Q=2/3 for charged leptons vs look-elsewhere null — 2026-12-15 (owner's idea: 1/x-type 'nice' relations; owner asked for a natural form)
experiments/N02_koide.py -> results/N02_koide.json. Masses typed from memory (e 0.51099895, mu 105.6583755, tau 1776.93±0.09 MeV; not re-verified). Spec frozen before the run.
Result: Q = 0.6666644634; |Q-2/3| = 2.2e-6 = 0.43 sigma_Q (sigma from the tau-mass error alone). Null (log-ratios uniform within a factor 10 of observed): P(|Q-2/3|<=delta) = 1.2e-5; generic wide hierarchies: 2.5e-6. Quarks with the same formula: Q_up = 0.849, Q_down = 0.731 (far from 2/3) => NOT a universal law of mass triples.
Natural geometric form (computed here): sqrt(m_i) = M [1 + sqrt2 cos(theta + 2 pi i/3)], i.e. the vector (sqrt m_e, sqrt m_mu, sqrt m_tau) makes an angle of 44.99991 deg with (1,1,1) (45 deg <=> Q=2/3). Fit: M = 17.7158 MeV^(1/2), theta = 2.31662 rad = 2pi/3 + 0.22222(5) where 2/9 = 0.222222; shift from tau-mass error ±6e-6 => theta = 2/9 within ~0.5 sigma.
Caveats: (1) post-hoc: Koide was chosen among many conceivable relations (look-elsewhere over formulas NOT corrected; a p~1e-5 against a restricted null is not a 4-sigma discovery); (2) it holds for POLE masses; with running masses at other scales it drifts; (3) theta=2/9 is a SECOND coincidence found after the first, with no
Bayesian correction; (4) fails for quarks and no accepted mechanism. Status: a precisely-satisfied pattern WITHOUT mechanism => evidence maturity 1 (observation), candidate for a modular/discrete-symmetry explanation: the form 1+sqrt2 cos(.) is a Z3-orbit structure (cyclic permutation of 3 families) — natural in A4/Z3-type flavour models.

## N03 — does Koide Q=2/3 extend to neutrino masses? — 2026-12-15 (exploratory, frozen spec in script)
experiments/N03_koide_neutrino.py -> results/N03_koide_neutrino.json. With NuFIT splittings (dm21=7.49e-5, dm31=2.513e-3 eV^2 NO; atm 2.484e-3 IO), Q(m1,m2,m3) over lightest mass 1e-6..0.5 eV ranges only [0.333, 0.582] (NO) and [0.333, 0.498] (IO): NO ROOT for Q=2/3 in either ordering.
(Control: Q=1/2 has one NO root, m_light=0.00079 eV, Sum=0.0596 eV, i.e. the arbitrary target is reachable while 2/3 is not.) Conclusion: the charged-lepton Koide relation does NOT extend to neutrinos (given the measured mass-squared splittings, a robust statement, no cosmology needed);
so it is not a universal property of the lepton sector (consistent with quarks failing, N02). Any mechanism must treat charged leptons specially.

## F01a — NPA level-1 on the noisy PR-box family reproduces Tsirelson — 2026-12-15 (branch F, run by me, no agent)
experiments/F01_npa_chsh.py (cvxpy 1.9.4 + SCS installed in .venv; first attempt with Clarabel panicked on a trivial-objective problem; switched to a max-t formulation, an implementation fix, criteria unchanged) -> results/F01_npa_chsh.json.
eta*_NPA1 = 0.70710685 (CHSH 2.8284274) vs 1/sqrt2 = 0.70710678: error 7e-8 (PASS < 1e-5). Local polytope LP: eta*=0.5 exactly (CHSH<=2). Random 2-qubit strategies: 1000/1000 within Tsirelson (max CHSH 2.33).
Disclosures: (1) spec control (ii) said 'no-signalling reaches 4'; my script reports eta_NS = null because it tests NPA-level-1 feasibility of eta=1 (the PR box), which is correctly INFEASIBLE in the quantum set; the NS polytope value 4 is textbook, not computed here. (2) the random-quantum control checks the CHSH bound, not NPA feasibility of each draw (spec said both). (3) Part (b), information causality, NOT run (needs a verbatim inequality extraction).
Meaning: a purely algebraic positivity condition (a 5x5 moment matrix on four +-1 observables) singles out 2*sqrt2 without postulating Hilbert space; known result (Tsirelson/NPA), reproduced, no new physics. Maturity 2 (reproduction).

## D1 stage 1 — anatomy of the failure (coordinator reading of results/D1_stage1.json) — 2026-12-15
Best models: S4_L3'_k1_E[1:1,1:3,1':3] and S4_L3_k1_E[1:3,1':1,1':3] with IDENTICAL chi2 274.03 and observables (likely the same model under the 3<->3' relabelling; census does not merge them) : s13=0.0224 (ok), r=0.0301 (ok), s12=0.490 (data 0.308±0.0115: 15.8 sigma), s23=0.402 (0.470±0.015: 4.5 sigma), delta=268 (212±34: 1.6 sigma); Sum m_nu of the rejected best point is in results/D1_stage1.json.
Same pattern as R03c Model I (that model is in this class): s13 and r are reachable, s12~0.5 is not => tau-only modular families drive s12^2 near 1/2 (a robust structural feature of these forms, not a fit failure). Best A4 models: chi2 ~2513 (s13=0.002, s23~1e-4, s12=0.48): even worse.
=> The 19-model sub-grammar fails mainly through s12^2 (and s23^2); useful design pointer: the surviving direction needs extra parameters in the neutrino sector (n_nu=3 models) or different charged-lepton structure, not different tau.

## N04 — look-elsewhere correction for the Koide relation — 2026-12-15
experiments/N04_koide_lookelsewhere.py -> results/N04_koide_lookelsewhere.json. Family chosen before running: 9 power-mean formulas f_{a,b}=sum m^a/(sum m^b)^(a/b) x 23 reduced rationals p/q (p,q<=6) = 207 (formula, value) pairs; hit if within 3 sigma_f (tau-mass error).
Observed: exactly ONE hit (Koide (1,1/2) at 2/3). Null (log-ratios uniform within a factor 10, 2e5 draws): mean hits 0.0026; P(null hits >= 1) = 0.0026 (about 2.8 sigma one-sided) AFTER correcting for 207 pairs. So the earlier p~1e-5 (single formula) degrades to ~3e-3 once the family is declared,
and the family itself is my post-hoc choice (it was built around Koide: partial circularity) and excludes other conceivable formula types. Verdict: suggestive but NOT significant at the 3-sigma level once look-elsewhere is applied; no mechanism => keep at maturity 1. Also note the window is tiny only because the tau mass is measured to 5e-5.

Cross-pipeline consistency (coordinator): the best D1 S4 content {1:k3, 1':k1, 1':k3} IS the field content of Penedo-Petcov Model I (R03c). R03c (my pipeline, calibration on s13,r only) gives s12^2 = 0.496 (printed matrix) / 0.504 (swapped); D1 (agent's independent pipeline, minimising the full 5-obs chi2) gives s12^2 = 0.490 at chi2=274.
Both independent pipelines agree on the structural miss s12^2 ~ 0.49-0.50 vs 0.308: this raises confidence in D1's solver beyond the agent's own validation (still not byte-level agreement; objectives differ, s23 differs: 0.40 vs 0.08/1.0 because D1 trades s23 against the others).

## D1 stage 2 — closure test with free complex couplings, 24 models with n_nu=3 (P=6 >= 5 obs) — 2026-12-15
experiments/D1_stage2_closure.py -> results/D1_stage2.json (spec frozen in docstring before the run; 30 Nelder-Mead starts/model, 350 iterations; runtime 895 s; run by me, no agent; reuses the D1 stage-1 charged-lepton solver and chi2).
Control (mock recovery from a random point of model 0): chi2 = 2.4e-4 (<1e-3 PASS).
Result: min chi2 over (6 params) per model: 8 of 24 reach chi2 <= 1 (best S4_L3'_k2_E[1:0,1:2,1':2] = 0.044, S4 six best 0.04-0.40 incl. 4 S4 models, A4 reach 0.34-0.82), 14 inconclusive (1<chi2<=9), 2 'closed' at >9 (A4 chi2 29 and 79; search-limited, 30 starts).
Reading: with 6 free real parameters against 5 observables these families fit (as the meta-pattern predicts) => NON-PREDICTIVE; NOT survivors. The informative content is negative+structural: the tau-only versions (stage 1) fail by 15 sigma on s12^2, and adding two complex couplings is what rescues the fit; the added freedom is exactly what makes it uninformative.
Next real test would need generalised CP (real couplings in the gCP basis -> 4 real params) — still not built — or fixing the two coupling ratios by a symmetry argument. Prediction targets for such models (Sum m_nu, m_bb, delta) from these P=6 fits are NOT meaningful until P<5.

## AUDIT — 2026-12-15 (coordinator, after phase 2)
Mechanical: all results/*.json and STATE.json parse; tree clean; 35 scripts, 30 result files. Fixed now: STATE.json was stale (iteration 20, D1 not in 'closed', next_actions listed done items) -> updated; requirements.txt (pip freeze, incl. cvxpy installed in phase 2) added; one 'Sum m_nu=?' placeholder in FINDINGS removed.
Issues found (not fixed, disclosed):
 1. Census DUPLICATES: of the 19 tau-only models only 14 give distinct chi2 (e.g. the two best S4 models are the same model under 3<->3' relabelling; several A4 pairs agree to 1e-9). '19 models / 186 models' over-counts the grammar; the verdict (0 survivors) is unaffected, the counts are. Stage 2: all 24 distinct.
 2. Two reward systems coexist: research.py (hand-entered components, still used for F01a, R02d etc.) and scoring.py (measured). Bandit selection still uses the hand-entered rewards -> contradicts the phase-2 rule until research.py reads scoring.py.
 3. D1 uses charged-lepton POLE mass ratios; modular models live at a high scale where the ratios differ by O(few %); mixing observables of hierarchical NO spectra barely run in the SM. Expected effect small vs chi2=274 but NOT checked.
 4. Koide sensitivity to the tau mass value (from memory): m_tau=1776.86 -> Q-2/3 = -6.2e-6 (1.2 sigma); 1776.93 -> -2.2e-6 (0.43 sigma). The 'within 1 sigma' statement depends on which PDG value is right; masses still not source-verified.
 5. Agent-reported controls in D1 stage 1 were checked from the JSON (positive: chi2 7.7e-26 recovery; negative: 2.5% of 200 random targets, median best chi2 322) but not re-run by me.
 6. Coverage gaps of the census grammar: L only as a triplet, e^c only singlets, kL<=3, Weinberg only, A4/S4 only; generalised CP basis missing => no predictive test yet for the 24 n_nu=3 models.
 7. Reward record z_miss for R03c_I (15.6) and some cpu_seconds are declared constants, not re-measured.
Verdict of audit: no result changes; all classifications stand (unresolved; closures as listed); weakest points are 1, 2 and 6.

## V01 — pipeline validation on published benchmark D-W2 (arXiv:2012.13390) — 2026-12-15 (fixes audit gap 'benchmarks unused')
experiments/V01_benchmark_W2.py -> results/V01_benchmark_W2.json. Spec frozen before run. Model W2 (A4, L~3 kL=2, E^c ~ 1,1'',1' with kE=0) IS census model A4_L3_k2_E[1:0,1':0,1'':0].
(a) The paper's three neutrino structures (weight-4 forms/contractions written from memory as a hypothesis) lie in the census invariant space: projection residuals 9e-16, 1e-15, 5e-16 => my memory formulas AND the census space confirmed.
(b) At the paper's tau=0.06026+1.01109i and real g2/g1=14.03290, g3/g1=1.14817, our charged-lepton solver + PMNS extraction gives s12^2=0.309312, s13^2=0.022418, s23^2=0.52713, r=0.029058, delta=197.462 deg vs paper 0.30933, 0.02242, 0.52707, 0.02906, 197.46 deg:
 max relative deviation 1.2e-4 with pole-mass ratios, 6.6e-5 with the paper's high-scale ratios (m_e/m_mu=0.00474, m_mu/m_tau=0.05857); delta agrees to 2e-4 deg for tau (the -conj(tau) image gives delta -> 360-delta, as expected). PASS.
Consequences: (1) the census + D1 pipeline is validated end-to-end against an independent published calculation (strongest validation so far); (2) audit item 3 (pole vs high-scale charged-lepton ratios) is NEGLIGIBLE (effect ~1e-4 relative); (3) the paper's basis = the a4 module (Feruglio) basis, and its couplings are REAL there (gCP) -> usable as a positive control for a gCP stage;
(4) W2's published prediction has Sum m_nu = 208 meV (m1..m3 from the paper) => excluded by Planck+BAO (<120 meV) and DESI; this gCP model, fitted to NuFIT 5.0, is cosmologically excluded.

## Audit item 1 — census duplicates (experiments/census_dedupe.py -> results/census_dedupe.json) — 2026-12-15
Projective fixed-tau fingerprint (v2; v1 with unit couplings was not invariant under tau-dependent row rescaling — replaced after the first run, both definitions documented in the script): S4 38 models -> 19 classes (every S4 model has a 3<->3' twin: P_net=2: 2->1, P_net=4: 6->3, 5: 18->9, 6: 12->6); A4 148 -> 148 classes (no fixed-tau duplicates).
BUT D1 stage 1 shows A4 pairs with chi2 equal to 1e-12 (e.g. 2518.5930834700/...712): these are equivalences that act on tau (e.g. tau -> -conj tau combined with 1'<->1'', or another modular image), invisible to a fixed-tau fingerprint. Corrected honest counts: S4 census = 19 distinct models; A4 = at most 148 (tau-equivalences not removed);
tau-only stage: 14 distinct chi2 values among 19 models. Verdicts unchanged; the 'number of models tested' should be quoted as 'at most 167 distinct (A4 <=148 + S4 19); the lower bound is NOT computed'.

## Audit item 2 — bandit now uses measured rewards (research.py select reads results/records.jsonl via scoring.py; 'record' with hand components deprecated) — 2026-12-15
Immediate consequences found: (a) the closed branch B08 (FOUNDATION) ranked first because a strong falsification earns a high reward -> its status set to 'closed' in STATE.json (it was still 'ready'); (b) after that, D_spectral ranks first for the same reason (R05a/R05b falsifications).
Design flaw (disclosed, not fixed): the master-prompt reward pays for falsification (F, I) but the bandit treats the reward as the branch's FUTURE value; a branch that has just been falsified is, in fact, LESS promising. Proposed fix (not applied, needs owner decision): use reward for credit, but rank branches by
expected information of the NEXT untested option (open options remaining x prior), and drop branches once their declared grammar is exhausted.

## Audit item 4 — lepton masses verified at source (coordinator; PDG 2024 summary table rpp2024-sum-leptons.pdf, pdftotext lines 9, 22, 70) — 2026-12-15
e 0.51099895000 ± 0.00000000015 MeV; mu 105.6583755 ± 0.0000023 MeV; tau 1776.93 ± 0.09 MeV: identical to the values used in N02-N04. Koide result Q-2/3 = -2.2e-6 (0.43 sigma) stands with sourced inputs; the 1776.86 alternative was an older value. Other N01 constants (alpha, m_p/m_e, sin^2thW, alpha_s) remain unverified at source.

## D1 stage 3 — generalised-CP test of the 24 n_nu=3 census models (P=4 < 5 observables) — 2026-12-15
experiments/D1_stage3_gcp.py -> results/D1_stage3_gcp.json (spec + decision rule frozen BEFORE results: script docstring and PROGRESS.md sec. 4; runtime 2964 s; run by me).
Positive control PASS: published W2 couplings lie in our gCP real subspace (residual 2e-16); W2's census model refits NuFIT 6.0 to chi2 1.67 (< 15.78 at the paper's NuFIT-5 point).
Main: 23 of 24 models reach chi2 <= 9 (pass threshold, dof 1); only A4_L3_k3_E[1:1,1':1,1'':1] fails (12.3). 18 of the survivors also satisfy Sum m_nu <= 0.120 eV.
NEGATIVE CONTROL (look-elsewhere): for 10 of 10 random targets (s12^2, s23^2 ~ U(0.2,0.8), s13^2 ~ U(0.01,0.05), r ~ U(0.01,0.06), delta ~ U(0,360)) at least one model reaches chi2 <= 9 (best chi2 per target 0.003-3.05) => frac = 1.0.
VERDICT by the frozen rule: 'FITS, NOT EVIDENCE'. With 4 real parameters for 5 observables, this family of 24 models fits essentially ANY data in the declared range; passing the NuFIT test carries no evidential weight. No SEED candidate; no node promotion.
Weak structural signal (not evidence; reported for completeness): many A4 survivors cluster at Sum m_nu ~0.084-0.117 eV, m_bb ~0.010-0.013 eV, delta ~208 deg (NO); clusters partly reflect duplicate models (identical chi2), so the multiplicity is not independent.
Disclosures: (1) importing V01 inside the positive control reset the charged-lepton ratios in D1 to the paper's high-scale values BEFORE the worker pool forked, so the whole stage-3 run used m_e/m_mu=0.00474, m_mu/m_tau=0.05857 instead of pole ratios (effect ~1e-4 by V01; deviation from spec);
(2) the negative control uses the NO sigmas for both orderings and only 6 starts per (model,target) — a weaker fitter than the main run, so the true chance-fit rate is if anything HIGHER than measured; (3) 10 targets only: frac=1.0 has a 95% lower bound ~0.74.
Consequence: inside A4/S4 Weinberg models, the sector is either too rigid (tau only: misses s12^2 by 15 sigma) or, with the 2 real gCP couplings, too flexible to test (fits random data). No intermediate predictive member exists in this grammar => grammar EXHAUSTED for SEED purposes (both sub-classes).

## K4.2 — N01 constants vs PDG 2024 physical-constants review (coordinator, pdftotext of rpp2024-rev-phys-constants.pdf lines 27, 35, 78) — 2026-12-15
alpha^-1 = 137.035999084(21) (CODATA 2018 table) with a footnote giving the latest world average 137.035999178(8); my value 137.035999177(21) (CODATA 2022 as remembered) agrees with the footnote to 1e-9 relative; m_p/m_e = 1836.15267343(11) (PDG table) vs my 1836.152673426(32): differ by 4e-12 relative.
Effect on N01: none (no hits at C<=16 for these targets at relative windows 1e-10..1e-8; shifts of the source values are within a few sigma and the grammar's nearest values are >1e-5 away). sin^2 theta_W(MZ) and alpha_s(MZ) values NOT found in the files fetched (still from memory).

## K2.2 — Asymptotic-safety Higgs criticality with a free transition scale (haiku extraction sources/as_higgs.md of arXiv:0912.0208 + 1707.01107; my 3-loop computation) — 2026-12-15
experiments/K22_as_higgs.py -> results/K22_as_higgs.json (+ results/K22_refined.json). Spec frozen in docstring (pass: exists k_tr with |dMt|<3 sigma and |dMh|<3 sigma; 1 free parameter k_tr, 2 predictions).
Source facts (haiku, NOT yet double-extracted): SW 2009 predict m_H = m_min = 126.3 GeV at m_t=171.2, alpha_s=0.1176, theory error ±2.2 GeV (eq. 12: m_min = 126.3 + (mt-171.2)/2.1*4.1 - (as-0.1176)/0.002*1.5); conditions lambda(k_tr)~0, beta_lambda(k_tr)~0, k_tr = M_P/sqrt(2 xi0) ~ 1e19 GeV for xi0~1; 5 gravity inputs by the haiku count (xi0, a_g, a_h, a_lambda, A_mu) — paper claims insensitivity.
Result (3-loop): along the curve {lambda=beta_lambda=0 at k_tr} the predicted (Mt, Mh) move together: k_tr=1.2e19 -> (174.42, 132.14) [29 sigma in Mh, reproduces R08F2]; k_tr=3.8e17 -> (170.93, 124.87); refined minimum chi2 = 7.56 (1 dof, p=0.006 = 2.75 sigma) at k_tr = 4.5e17 GeV with (Mt, Mh) = (171.12, 125.25): pass by the frozen criterion (|dMt| 2.9 sigma, |dMh| 1.2 sigma at grid point; marginal).
SW eq.(12) with modern inputs (mt=172.57, alpha_s=0.118 from memory): m_min = 128.7 GeV, 1.6 sigma above 125.15 in SW's own theory error 2.2 GeV; with the 3-loop theory error (~0.4, as SW state possible) it would be ~9 sigma — consistent with our k_tr=M_P result (29 sigma).
Interpretation: (i) criticality at the NATURAL scale (k_tr~M_P, xi0~1) is falsified (29 sigma, robust to 3-loop and yb/ytau); (ii) it is marginally viable (2.75 sigma, 1 dof) only if k_tr is fine-tuned to ~4.5e17 GeV, i.e. xi0 ~ 350 — which the theory does not predict (free parameter that moves BOTH predictions: not an independent test), and the top mass then sits at 171.1, 2.7 sigma below the measured 173.34;
(iii) so the 2009 'prediction of 126 GeV' was a consequence of m_t=171.2 (older value): updating m_t to the present value moves the AS prediction away. Classification: conditional/marginal, no predictive power beyond what 1 free parameter buys; maturity 2 (computed, controlled by R08F2).
Control note (disclosed): the control 'k_tr=1.2e19 reproduces R08F2 within 1e-3' printed False because the grid point is 10^19.08=1.2023e19 vs R08F2's 1.2e19 (Mt 174.416 vs 174.414, Mh 132.138 vs 132.134 — differences 2e-3, 4e-3 GeV). Criterion NOT relaxed; reported as a failed tolerance with explained cause, effect on conclusions nil.
Inputs not verified at source: Mt=173.34±0.82, Mh=125.15±0.24 (R08F values), yb/ytau tree-level estimates (R08F2 declared).

## K1.1 — quark + lepton single-tau models from the literature (haiku extraction sources/quark_benchmarks.md; NOT yet double-extracted) — 2026-12-15
Briefed IDs were wrong (1907.04716 = radiative seesaw, 2006.03058 = S4' formalism); agent found: (A) Ding-Lisi-Marrone arXiv:2409.15823 (2O, 14 real params for 22 observables, 18 in chi2; chi2_comb = 20.3 for 18-14 = 4 dof, i.e. a POOR joint fit: p~5e-4; sin^2 th12 off by 3.2 sigma, m_s/m_b by 2.7 sigma),
(B) Yao-Lu-Ding 2012.13390 (A4+gCP, 16 params / 22 obs, no chi2 in text), (C) Liu-Yao-Ding 2006.10722 (S4', 15 params / 22 obs). Parameters/observables ~ 14-16 / 22: such models ARE in the predictive regime (P < N_obs) but Model A's own joint fit is poor.
KEY literature fact for the 'linked constants' hypothesis (Model A, Table 4/p.13): independent fits give tau_leptons-only = -0.192+1.083i and tau_quarks-only = -0.201+1.057i, combined -0.202+1.071i: the lepton-only and quark-only moduli agree within ~0.03. Caveat: the quark-only fit has 10 data / 10 parameters (non-predictive) and lepton-only 8 data / 6 parameters;
a coincidence of two tau's within 0.03 has chance probability ~ (pi 0.03^2)/(allowed region area ~1) ~ 3e-3 for uniformly random tau, but best-fit tau's of such models cluster near Im tau ~ 1 (hierarchies need it), so the chance level is higher — NOT quantified. Same group/papers: 'the 22 observables' count not reproducible from the equations listed (agent caveat).
Data used for our K1.3a test: quark masses/CKM at the GUT scale from Model A Table 2 (tan beta=5, M_SUSY=10 TeV).

## K1.3a — quark-only census test: CKM from tau alone (599 (up,down) pairs, n_i=1 rows, A4/S4) — 2026-12-15
experiments/K13_quark_tau.py -> results/K13_quark_tau.json (spec frozen in docstring; run by me, 2684 s). Quark mass ratios at the GUT scale (Table 2 of 2409.15823) fix the six row scales (treated as exact); tau (2 real) must produce theta12, theta13, theta23, delta_CKM (dof = 2; pass chi2 <= 11.83).
RESULT: 0 survivors of 599 pairs. Best chi2 = 5224 (A4, kL=1): theta12 = 0.2270 (data 0.2274) but theta13 = 3.3e-4 (0.00349±0.00013), theta23 = 1.4e-3 (0.0400±0.0006), delta = 0.008 deg (69.2±3.1): the Cabibbo angle is reachable, the small angles and the phase are not.
The best polished pair is the same as the best grid pair up to a branch/relabelling; the top-10 are numerically identical (duplicates by tau-equivalence, not independent). Negative control: all 20 random CKM-like targets also unreachable (min chi2 5e3-4e4) => the grammar is not 'too flexible' here; it is too rigid for quarks.
Controls: (P) mock-recovery from model's own outputs (5 draws) returns chi2 = 0 exactly (a consistency check of grid search, tautological; it was promised in the spec but not implemented in the script: run afterwards, disclosed); validity of the branch solver is inherited from V01 (published W2 reproduced to 1e-4).
Not checked: (a) using the quark mass ratio errors; (b) tan(beta)/threshold dependence of GUT-scale ratios (three papers use three different inputs); (c) up/down triples with n_i>1 (extra couplings), which is what the literature models (14-16 parameters) use; (d) different Q irreps/weights outside the lepton census grid (Q is taken as L with same weight).
Gate result (PLAN K1.3): tau-only common-modulus is CLOSED for quarks in this grammar; the lepton -> quark prediction cannot be tested with P_q = 0. Next gate: allow ONE extra real coupling in exactly one row (P=3, dof=1) — beyond this the quark sector is again non-predictive (4 obs, P_q>=4).

## K4.3 — D1 stage 3 re-run with POLE charged-lepton ratios (V01 import side-effect fixed) — 2026-12-15
results/D1_stage3_gcp_pole.json (original with the paper's high-scale ratios kept). Same frozen spec, same seeds. Outcome: SAME conclusions — 23/24 models pass chi2<=9, the pass sets are identical, 18 cosmology-compatible, negative control frac 1.0 (10/10 random targets fitted). Positive control passes (W2 refit chi2 1.670 vs 1.671).
Sensitivity note (disclosed): individual chi2 minima differ between the two runs by up to 7.3 (S4_L3'_k2_E[1:0,1:2,1':2]: 0.30 -> 7.57; A4_L3_k3: 12.3 -> 19.2; S4_L3_k2_E[1:2,1':0,1':2]: 0.10 -> 3.06; others < 0.4). So (i) the fit minima of some S4 models are NOT converged to < 1 chi2 unit by 40 Nelder-Mead starts (or are sensitive to the ~1e-3 change of the mass ratios), (ii) quoted per-model chi2 values should be read with +-O(5) uncertainty; the threshold-based verdict is robust for models far from 9 and not for those with chi2 in 3-9.

## N05 — same-generation down-quark / charged-lepton relations at the GUT scale (owner's 'linked constants' idea, mechanism-motivated) — 2026-12-15
experiments/N05_gut_mass_relations.py -> results/N05_gut_mass_relations.json (inputs: haiku extraction of 2409.15823 [tan beta=5] and 2012.13390 [tan beta=10], single extraction, not double-checked; spec frozen before run).
Values (A / B): m_b/m_tau = 0.746 / 0.743 (SU(5): 1); m_s/m_mu = 0.231 / 0.232 (Georgi-Jarlskog: 1/3); m_d/m_e = 2.46 / 2.47 (GJ: 3). Pulls with experimental errors only: -27 / -7.8 / -1.6 sigma (A); with an added 20% theory (threshold) error: -1.7 / -2.1 / -0.9 sigma.
Reading: at 20% theory uncertainty all three relations hold at <= 2.1 sigma, but the precision is low and the 20% was chosen by me (SUSY/GUT thresholds are model dependent, 10-30%). All three ratios sit BELOW their target by 25%, 31%, 18%: same sign — compatible with a common threshold-type correction (qualitative hint, not a result).
Look-elsewhere: the 'simple number' targets {1/3,1/2,1,2,3,6,9} are within 20% of ~50% of random ratios (null expectation 2.96 hits of 6; observed 2): no excess; the 6 ratios are strongly correlated (shared inputs).
Status: known textbook GUT-motivated relations (not new), consistent at the level the inputs allow; they are the one family of 'linked constants' with a mechanism that survived a first look (maturity 1; no predictive test). To raise maturity one needs a model predicting the threshold correction (single parameter) and then a held-out ratio (e.g. m_s m_d / m_mu m_e relation, or m_b/m_tau at several tan beta).

## N05b — one common factor for the three GUT relations (POST-HOC hypothesis, formed after seeing N05) — 2026-12-15
experiments/N05b_common_factor.py -> results/N05b_common_factor.json. Inputs: Model A (tan beta=5) as in N05, full covariance in log space (shared inputs mb, mtau, ms/mb, mmu/mtau handled).
x = (R_b, 3 R_s, R_d/3) = (0.746, 0.693, 0.820): the SU(5)/Georgi-Jarlskog targets (1, 1/3, 3) divided out. H1: x1=x2=x3=f: GLS f = 0.746, chi2 = 3.66 for 2 dof (p = 0.16) => holds. Threshold-free combinations: x2/x1 = 0.93 (log dev -1.33 sigma), x3/x2 = 1.18 (+1.37 sigma): both consistent with 1.
Informativeness: for random log-uniform (factor 3) triples with the same covariance only 4.7% pass H1 => the test has some power (p ~ 0.05 against a generic null) — NOT strong. HONEST CAVEATS: (1) H1 was constructed AFTER N05 showed the same-sign deficit (post hoc; no correction); (2) the GJ targets 1, 1/3, 3 are textbook (a priori), but the choice of 'one common factor' is not; (3) f = 0.75 equals a 25% threshold correction, i.e. an unexplained parameter — a model with a predicted f (e.g. from tan beta / SUSY thresholds) would turn this into a test;
(4) single data set (tan beta = 5 values, haiku-extracted once); the tan beta = 10 set gives the same numbers (N05) but is NOT independent. Verdict: weak hint of linked down-quark/lepton masses via a GUT-type structure with one free common factor; maturity 1; test next: predicted f from SUSY thresholds (needs tan beta dependence) — otherwise parked.

K1.1/N05 provenance update: the quark and charged-lepton GUT-scale inputs (Table 2, Eq. 3.6, Table 4, Table 3 of 2409.15823; Eq. 56, 49, 68 of 2012.13390) were independently re-extracted by a second haiku agent: 37 MATCH, 0 MISMATCH, 0 NOT FOUND (sources/quark_benchmarks_check.md). Inputs of K13/N05/N05b are therefore double-extracted.

## REVIEW RESPONSE — adversarial review of phase 3 (REVIEW_phase3.md, sonnet reviewer; each number below re-computed by me) — 2026-12-15
Accepted and corrected (these CORRECTIONS SUPERSEDE the earlier wording in the sections named):
1. K2.2 (HIGH, confirmed). The 'marginal 2.75 sigma' depends on the measured top mass. Minimum chi2 along the k_tr curve (1 dof; Mh=125.15±0.24): Mt=173.34±0.82 (R08F) -> 7.56 (p=0.006); Mt=173.1±0.9 -> 5.0 (p=0.025); Mt=172.57 with sigma hypot(0.29,0.3) -> 11.95 (p=0.0005); 172.57±0.29 -> 22.9. => the criticality-with-free-k_tr hypothesis is NOT robustly viable: with the PDG-2024 direct Mt it is excluded at ~3.5 sigma. (Caveat: the direct-measurement MC mass vs pole mass scheme difference of ~0.3-1 GeV is the whole issue;
   the 173.34 value also came with my own error model.) K2.2 classification changed from 'marginal' to 'input-dependent, not robustly viable'. Additional criticisms accepted: frozen pass rule was a box (|dMt|<3 and |dMh|<3 ~ chi2<=18 for 2 dof) on a 1-dof model; alpha_s, theory errors and gravity inputs not varied; 'consistent with the M_P result' for SW eq.12 should read 'same direction, 9 sigma vs 29 sigma'; grid-point (2.9/1.2 sigma at 3.8e17) and refined (chi2 7.56 at 4.5e17) are different points.
2. N05b (HIGH, confirmed). The '4.7%' is P(null chi2 <= 11.83), the gate pass rate, not a p-value; it depends on the arbitrary null window. P(null chi2 <= 3.656) = 10.0% (x1.5 window), 1.5% (x3), 0.36% (x10), 0.15% (x30); gate pass rates 27.7%/4.7%/1.1%/0.5%. Power is set mostly by x3 = R_d/3 (13.6% log error). Correct reading: evidence for H1 is weak and window dependent (p between 0.15% and 10%), H1 is post hoc, RG-correlated input errors ignored, a common 25% deficit at tan beta=5 is not obviously threshold-like. Hint downgraded to 'consistent, not evidence'.
3. D1 stage 3 (MEDIUM, accepted). 'P=4, dof=1, chi2<=9' is the continuous count only; the search also minimises over 24 models (many duplicates with identical chi2), 2 orderings and ~6 charged-lepton branches, and delta has sigma 34 deg, so the effective dof is ~0 and the chi2<=9 gate is not a calibrated test. The negative control (10/10) is the valid calibration; it covers the discrete freedom. Wording corrected: 'fits ANY data IN THE BOX around NuFIT', not 'any data'. Per-model chi2 are not converged (pole rerun moved some by up to 7.3): quote the pass set, not individual values. The 'weak structural signal' (delta~208, Sum~0.084) is mostly duplicate models and a target-circular delta: WITHDRAWN.
4. K1.3a (MEDIUM, accepted). The 'random-target control => grammar not too flexible' sentence is unsupported (the real tiny CKM errors make any target unreachable): WITHDRAWN. Headline result (0/599 pairs, best chi2 5224) stands.
5. N04 (MEDIUM, accepted): P(any hit)=0.0029/0.0026/0.0022/0.0018 for windows x3/x10/x100/x1000 (insensitive); but the value is set by the tau-mass precision (with 1e-3 relative error: ~0.05), and Koide alone has P~8e-5, so the family correction is ~33x. Verdict 'suggestive, not significant' stands; the quoted 2.8 sigma is a property of the measurement precision.
6. Positive control for stage 3 is weak (paper point is a feasible start): noted; recovery of the paper tau from random starts NOT done (open).
7. Numbers cross-checked by the reviewer against JSON files: all matched (18 cosmology-compatible, frac 1.0, K22 refined 7.558 @ 4.54e17, xi0=350, N05b chi2 3.656, f=0.746).
Open items from the review: re-fit K2.2 with alpha_s nuisance + theory error on Mh; N05b with RG-correlated errors and tan beta trend; stage 3 re-polish with more iterations; tau-recovery positive control.

## K2.2b — AS-Higgs with free k_tr AND alpha_s nuisance (answer to review item 1/2; experiments/K22b_as_higgs_nuisance.py -> results/K22b_as_higgs_nuisance.json) — 2026-12-15
Spec frozen in docstring (3 data points Mt, Mh, alpha_s; 2 parameters log k_tr, alpha_s; 1 dof; viable iff chi2 <= 9). Results: S1 (Mt=173.34±0.82): chi2 = 7.30, k_tr = 10^17.61 = 4.1e17, alpha_s = 0.1190; S2 (Mt=172.57±0.42): chi2 = 8.77, k_tr = 3.6e17, alpha_s = 0.1197 (+1.9 sigma pull); S3 (Mt=172.57 with +-0.7 scheme systematic): chi2 = 3.42, alpha_s = 0.1187.
CORRECTION of my REVIEW-RESPONSE item 1: the reviewer's/my 'excluded at ~3.5 sigma for Mt=172.57' was WITHOUT an alpha_s nuisance; with alpha_s free (prior 0.1180±0.0009) the minimum chi2 is 8.8 (S2) i.e. just inside the 3-sigma gate, and 3.4-7.3 for the other scenarios. Final reading: asymptotic-safety criticality is (i) falsified at the natural scale k_tr ~ M_P (29 sigma, robust),
(ii) NOT excluded when the transition scale is a free parameter tuned to ~4e17 GeV (xi0 ~ 350-450), at the price of an alpha_s pull of up to +1.9 sigma (S2) and Mt below the measured value by ~2 GeV; chi2 = 3.4-8.8 for 1 dof. (iii) 'Not excluded' != 'predicted': the parameter k_tr moves both Mt* and Mh* and its natural value is falsified. Maturity 2; no predictive claim. Caveats: matching uses R08F's LINEARISED (Buttazzo) formulae extrapolated 2 GeV in Mt; alpha_s=0.1180±0.0009 from memory; gravity inputs not varied.

## D1 stage 3 polish (review item 7; experiments/D1_stage3_polish.py -> results/D1_stage3_polish.json) — 2026-12-15
Nelder-Mead (2000 it x3 restarts) from the best theta of BOTH stage-3 runs for each of the 24 models. Result: ALL 24 models reach chi2 <= 9 (previous 23/24): the last failing model A4_L3_k3_E[1:1,1':1,1'':1] polishes from 12.3 (19.2 in the pole run) to 7.20. Several models improved massively from the noisy runs (A4_L3_k2_E[1:2,1':0,1'':2] 4.16 -> 0.017, A4_L3_k2_E[1:0,1':2,1'':0] 0.705 -> 0.185); minima are now stable at 0.007-7.2 (median ~0.2).
=> The earlier per-model chi2 values (and the 1-model 'failure') were fit noise, as the reviewer suspected. Final statement: with 4 real parameters (tau + 2 gCP couplings) EVERY census n_nu=3 A4/S4 Weinberg model fits NuFIT 6.0 at chi2 <= 7.2, and random targets in the NuFIT box are fitted too (10/10): the family is uninformative. Stage-3 verdict 'fits, not evidence' strengthened.

## Information-accounting remark for the gCP census (ESTIMATE, not a computed accounting) — 2026-12-15
A 4-parameter family explaining 5 observables can save at most the information content of ONE observable, ~log2(range/sigma): delta 360/34 -> 3.4 bits; s23 1/0.015 -> 6.1 bits; s12 1/0.0115 -> 6.4 bits (ranges [0,1] as in R03a_accounting). The structure menu (which of ~24 models, group/weights) costs log2(24) ~ 4.6 bits at minimum, and the 10/10 random-target fits show the family would fit different data equally well. Hence the best-case net gain is a few bits and plausibly <= 0 — consistent with 'fits, not evidence', but NOT a measured result (no Fisher widths computed for stage 3). A proper accounting needs per-model Jacobians across the discrete branches (not built).

## D1 step 5a — A4 see-saw census (sonnet agent: experiments/census_seesaw.py -> results/census_seesaw.json) — 2026-12-15
Grammar: A4, L~3 kL in {1,2,3}, N^c ~ 3 or singlet triple, kN in 0..4, Dirac weight kL+kN even, Majorana weight 2kN, M_nu = -M_D^T M_R^-1 M_D. 14 models exist (rest odd weights), 12 valid (M_R invertible, rank-3 M_nu), all 12 gCP-clean with X=1. Counts by (n_D, n_M, P_gCP): (2,1,3) x2, (3,2,5) x2, (4,3,7) x2, (4,1,5), (3,4,7), (5,3,8), (6,2,8), (5,5,10), (6,6,12).
ONLY 2 PREDICTIVE (P<=4) models: A4_L3_k1_N3_k1 and A4_L3_k2_N3_k0 (P=3). Agent validations: covariance residual 2.6e-14; published see-saw S2 (2012.13390) reproduced to 7.6e-5 (kL=-1, outside census range).
Coordinator checks: for both predictive models M_nu is symmetric (1e-16) and satisfies the gCP relation M_nu(-conj tau) = conj M_nu(tau) with real couplings in the supplied real bases to 1e-14 (independent random couplings).
Not implemented (disclosed by agent): S4, singlet N^c with distinct weights, non-trivial CP matrix X. Stage 4 (34 combinations of the 2 models with the 17 charged-lepton structures) launched: experiments/D1_stage4_seesaw.py.

## D1 stage 4 — A4 see-saw, P_gCP = 3 (34 combinations = 2 see-saw models x 17 charged-lepton structures) — 2026-12-15
experiments/D1_stage4_seesaw.py -> results/D1_stage4_seesaw.json (spec + verdict rule frozen in docstring BEFORE results; runtime 2566 s; 40 starts + polish per combo; pass chi2 <= 11.83 (nominal dof 2)).
RESULT: 19 of 34 combos reach chi2 <= 11.83; best 0.25 (A4_L3_k2_N3_k0 with charged structures [1:0,1':2,1'':2] / [1:0,1:2,1'':2] / [1:0,1:2,1'':0], inverted ordering, Sum m_nu = 0.113 eV, m_bb = 48 meV, delta = 263 deg); next 2.80 (same see-saw, other charged rows, NO?? ord=0, Sum 0.151, m_bb 43 meV); the kL=1 see-saw model reaches 3.73-4.65 (Sum 0.067 eV, m_bb ~ 0, delta 207 deg, NO).
NEGATIVE CONTROL (frozen rule): 7 of 10 random targets (NuFIT box) are also fitted (chi2<=11.83) by at least one of the 34 combos => 'FITS, NOT EVIDENCE' by the frozen verdict rule (threshold 0.3). The P=3 family is clearly LESS flexible than the P=4 Weinberg family (7/10 vs 10/10) but still too flexible to give evidential weight.
POSITIVE CONTROL: mock recovery from the model's own random point succeeded for 2 of 4 combos (chi2 5e-14, 7e-14) and FAILED for 2 (163 and 41.8, both in the kL=2 see-saw block: combos 17 and 22) with the 8-start search => the search is NOT reliable for the kL=2 block; chi2 values of 21.7-1130 reported for other combos of that block may be search failures, not true minima. All 'closed' combos (15 of 34) are therefore search-limited (upper bounds on the true minimum); the survivors are real (chi2 values are attained values).
Predictions archived (NOT evidence): kL=2 see-saw best points favour inverted ordering with Sum m_nu ~ 0.113 eV (just below Planck+BAO 0.12 eV, above DESI-LCDM 0.064) and m_bb ~ 48 meV (probed by next-generation 0nubb searches ~ 10-50 meV: a falsifiable statement for this model class); kL=1 model: normal ordering, Sum 0.067 eV, m_bb ~ 0.
Many survivors are duplicates (identical chi2 and observables across charged structures): the number of independent survivors is ~5 (distinct chi2 values 0.25, 2.80, 3.73, 4.64, 11.49).
Meaning for 'linked constants': even the first genuinely constrained (P=3 < 5) minimal see-saw modular models (dof 2) can be fit to NuFIT, and 70% of random targets, so the neutrino sector alone cannot discriminate; the real test must add held-out observables from other sectors (quarks: K1.3a closed at P_q=0; GUT relations: weak).

## D1 stage 4b — re-scan of the 15 non-passing combos (120 starts x 500 it + polish; experiments/D1_stage4b_rescan.py -> results/D1_stage4b_rescan.json) — 2026-12-15
Motivation: stage-4 positive control failed for 2/4 combos (search-limited). RESULT: 3 of 15 combos move to chi2 <= 11.83 (0.095, 0.250, 11.49), several others improve a lot (315 -> 57, 985 -> 55, 93 -> 18.6), 6 combos do not move at all (93.2, 130.9, 985.8, 1130 identical to stage 4: these are most likely true local-minimum floors, or a structural obstruction, not search failure). => survivors rise from 19 to 22 of 34; the stage-4 'closed' statement was search-limited as flagged; the verdict 'fits, not evidence' is unchanged (negative fraction can only rise with a better search). Lesson: for these landscapes 40 starts are not enough; chi2 for non-passing combos remain upper bounds.

## CORRECTIONS after the cross-repo reviews (REVIEW_crossrepo.md, REVIEW_independent.md, FIXLIST.md) — 2026-12-15
### K2.2c — FOUNDATION forms with SOURCED inputs (experiments/K22c_sourced_inputs.py -> results/K22c_sourced_inputs.json)
Inputs from clickbytes/SEED data/pdg-2024/values.md (alpha_s 0.1180±0.0009, Mt direct 172.57±0.29, Mt pole 172.4±0.7, MW 80.3692) and the lab's Mh 125.20±0.11. Replaces the memory-typed inputs of K22/K22b (alpha_s 0.1184, MW 80.384, Mh 125.15±0.24).
- F1-end (lambda(M_Pl)=0): critical Mt = 170.973 GeV vs SEED E1 170.97 ± 0.48: independent engine agrees to 0.003 GeV.
- F1+F2-end at M_Pl: (Mt*, Mh*) = (174.21, 132.03) vs SEED lambda-verdict.md Mh 131.97 (4.4 sigma there): agreement 0.06 GeV. The earlier '29 sigma' was this same point with the experimental Mh error only: WITHDRAWN as a headline; the lab's 4.4 sigma is the reference statement.
- Tangency (lambda=beta=0 at a free scale; DESSERT P14/P15, AVED, ToO): mu* = 4.8e17 GeV (fixed alpha_s) = lab's 4.8e17; Mt* = 170.95 vs lab 170.776 (0.17 GeV). chi2 (1 dof): T1 direct Mt ±0.29: 30.6 (alpha_s fixed), 12.6 (alpha_s nuisance, +2.7 sigma pull); T2 +0.5 GeV MC-vs-pole: 7.9 / 5.8; T3 pole 172.4±0.7: 4.3 / 3.5. Reading: tangency in the SM alone is excluded if the direct (MC) top mass is read as the pole mass with its quoted error, and viable if a definition uncertainty >= 0.5 GeV or the cross-section pole mass is used; the same dependence as DESSERT P7 (3.5 sigma, 2.4 with an extra half GeV). FOUNDATION stays an open, input-dependent path.
- Tangency is 2 conditions - 1 scale = 1 net relation Mt(Mh, alpha_s) (earlier '0 net' in REVIEW_crossrepo B was wrong).
### K1.3b — K13 checks (sonnet agent; experiments/K13b_a4_bounds_check.py -> results/K13b_a4_bounds_check.json; coordinator checked the JSON)
- The analytic bounds of the earlier A4 study (a4-composite-seed README lines 18, 20-22, 58, 85-87) apply to Y = a D C with all rows weight 2 and a common circulant C; they do NOT apply to K13's grammar (independent row weights, hierarchical, mixed form weights) and do not explain its closure.
- CKM extraction convention validated: K13's convention reproduces Model B of arXiv:2012.13390 (A4, Q~3) to 3.5e-4 in angles and 0.0006 deg in delta. No bug; 0/599 and best chi2 5224 stand. Model B fits because some rows carry two couplings: the K1 gate with one extra coupling per row is the next test.
### Wording corrections (supersede earlier sections)
- K13 is a QUARK-ONLY test (tau fitted to the 4 CKM numbers, quark mass ratios imposed); the lepton-quark link through a common tau was NOT tested. Open positive hint: Model A (2409.15823) lepton-only tau -0.192+1.083i vs quark-only -0.201+1.057i (within ~0.03; quark-only fit 10 data for 10 parameters). E7 (Criado-Feruglio 2018 model 2) tau -0.2005+1.0578i is within 0.002 of Model A's quark-only tau: source relation not checked.
- Archived see-saw predictions: chi2 0.095 point = IO, Sum 0.101 eV, m_bb 46 meV, delta 279 deg; chi2 0.25 point = IO, 0.113 eV, 48 meV, 263 deg. gCP polished Sum: 0.076-0.355 eV plus one unphysical point (383.8 eV); 18/24 below 0.12 eV; none below DESI 2025 LCDM bound 0.064 eV (value from SEED predictions.md), all below the evolving-dark-energy bound 0.163 eV except the 0.18-0.355 and 383.8 points.
- Koide: single-formula p (N02 JSON) = 1.15e-5 (window x10) / 2.5e-6 (wide); family P (N04) = 0.0026. The '8e-5' was a reviewer estimate: withdrawn.
- Memory-typed inputs that entered results: alpha_s 0.1184 and MW 80.384 (R08F), Mh 125.15±0.24 (R08F/K22/K22b), alpha_s 0.1180±0.0009 (K22b; coincides with PDG), N01 numerology targets, quark masses in N02. K22c supersedes the K22/K22b numbers; N01/N02 inputs not yet replaced.
- Review recomputations archived: experiments/review_n05b_windows.py (-> results/review_n05b_windows.json), experiments/review_k22_fixed_alphas.py.
