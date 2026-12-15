# FINAL — current best answer to the SEED problem (interim, checkpoint after ~20 iterations, 2026-12-14)

**Completion classification: NONE REACHED. No SEED candidate exists. Problem unresolved.**
(Closest available terminal label for the work so far: PARTIAL_SOLUTION in the sense of "established limitations + calibrated instruments", NOT a partial derivation of physics.)

## 1. Best current SEED candidate
None. No structure has derived any previously independent physical parameter. The strongest *surviving* items are conditional mechanisms, listed in §5.

## 2. Complete mathematical specification
Not applicable (no candidate).

## 3. Independent input inventory (R01, R02, R02c)
- Effective-Lagrangian parameters (rank of orbit map, numerical): SM 19; +Majorana neutrino masses 28; +5 cosmological = 33 (model-dependent).
- Further inputs NOT counted in those numbers and NOT derived by anything done so far: gauge group SU(3)xSU(2)xU(1), rep content/chirality, Higgs doublet, n_g, U(1)_Y normalisation.
- Anomaly cancellation: for fixed content, fixes hypercharges up to normalisation (discrete branches); adding a singlet opens a continuous B-L direction; does NOT constrain n_g. With generic (observed, mixing-allowing) Yukawa textures only {Y, B-L} are anomaly-free abelian charges; diagonal textures leave 6 (R02d).
- n_g bracket {3,4,5} only under extra assumptions (asymptotic freedom of SU(2), CP phase), R02c.

## 4. Derived laws and parameters
None new. Reproduced: SM anomaly structure, flavour-sector parameter counts, tree-level EW relations, SM RG running (3-loop, matches literature), Litim–Sannino UV fixed point and its coupling reduction (control).

## 5. Surviving mechanisms (conditional, no independent evidence of relevance to our universe)
- B04/B02 UV critical surface reducing couplings: reproduced and source-verified in the Litim–Sannino model (4 couplings -> 1 relevant direction). eps, Nc, Nf are inputs. Not connected to the SM.
- C02 A4 modular see-saw (Feruglio Example 3): can fit r, s12^2, s13^2, s23^2 exactly (4 params for 4 observables, 12 discrete options) — no predictive power beyond a multi-valued delta_CP; large-Sum m_nu tension for the solutions found is NOT established as structural (challenge 1) — challenge 2 (R03b_challenge_lowsum_polish): 351 exact fits, all Sum>=0.2435 eV; see FINDINGS.

## 6. Rejected hypotheses (this scope)
- A4 pure-Weinberg modular model (Example 1, tau only): falsified, chi2_cal=1722 vs 9 (R03a).
- S4 modular Model I (k_L=1, tau only): falsified on held-out s12^2, s23^2 (R03c; matches the paper's own statement).
- META-PATTERN (R03a-c): every modular model with few parameters (P<observables) failed; every model that fits has P >= number of dimensionless observables, hence no predictive power, and the modular structure shows no advantage over random complex triplets in matched-trial controls.
- FOUNDATION in exact SM-only form (lambda(M_Pl)=0 and beta_lambda(M_Pl)=0, 3-loop running): requires Mh*=132.1 GeV, 29 sigma away (15 sigma with reduced Planck mass); robust to 3-loop terms (R08F2).
- SM-only gauge-coupling unification at one scale: minimum spread 3.7% (50-70x input uncertainty) (R05a). MSSM-like content reduces the spread to 0.5% but its retrospective alpha3 prediction misses by 3-6% (6 sigma_input) without threshold corrections (R05b, inconclusive for the real MSSM) and adds field content + M_S as new inputs.
- (Inherited, not re-tested) H0 gravity-matter branch closed.

## 7. Strongest counterexamples
- R03a (A4 Weinberg) — s13^2 structurally too large (min 0.47 among NO points).
- R08F2 — exact criticality at M_Pl misses Mh by ~29 sigma; only a delta-beta of ~1.3e-4 (from BSM thresholds) would rescue it (omitted SM loops are 70x smaller).
- R05a — gauge crossings span 3.3 decades.

## 8. Information-compression comparison
Declared encoding (experiments/accounting.py). R03a: gain = -1237 bits (robust to menu sizes). R03b: 4 continuous params + ~15 bits of discrete structure choices for 4 observables: central gain -20 bits, range [-47,+6] over sensitivity grid (no robust compression). R03c Model II: 6 params for 5 observables: gain expected <=0 (not computed).

## 9. Independent predictions and uncertainties
None that are independent and confirmed. R03b delta_CP is multi-valued (65..295 deg).

## 10. Remaining unexplained components
Everything: origin of gauge group, content, n_g=3, masses, mixings, couplings, baryon asymmetry, cosmology, initial state.

## 11. Updated research graph and ratings
See STATE.json (nodes, branches, reward_history). Closed: A4-Weinberg, exact SM-only FOUNDATION, SM-only gauge unification. Not yet explored: baryogenesis (E03/C08: BLOCKED — no surviving flavour model with predictive power; leptogenesis would add >=3 parameters), spectral generators beyond the unification test (D01/D06), quantum/information reconstruction (F, never run), A5 modular models, S4 models with larger weights, recursive structures beyond G04.

## 12. Dashboard (evidence, not probability)
```
Mathematical consistency          [GREEN: anomaly structure for fixed content (R02); YELLOW overall]
Origin of physical laws           [GRAY]
Quantum structure                 [GRAY]
Spacetime and geometry            [GRAY]
Particle symmetries               [RED for A4-Weinberg, SM-only unification; YELLOW A4 see-saw]
Independent physical constants    [GRAY: 28 counted, none derived]
Masses and interactions           [YELLOW: conditional fits only, no prediction]
Matter-antimatter asymmetry       [GRAY]
Cosmological dynamics             [GRAY]
Initial-state selection           [GRAY]
Cross-sector predictions          [GRAY]
Independent experimental proof    [GRAY]
```

## 13. Minimal reproduction
Reproducibility: R01, R02, R02c, R07a, R07b, R08F2 re-run and byte-identical (2026-12-14). `cd SEED; .venv/bin/python experiments/<script>.py` (venv: numpy, scipy, sympy, mpmath). Order: R01_inventory, R02_anomaly, R02c_ngen_constraints, R07_litim_sannino, R07b_ls_four_couplings, modular_a4, a4_lepton_model, R02d_family_u1, R03a_weinberg_tau, R03b_seesaw_fit (+R03b_challenge_sum_mnu, R03b_challenge_lowsum_polish), modular_s4, R03c_s4_models (+R03c_challenge_sum_mnu), R08F2_foundation_3loop, R05a_gauge_unification, R05b_mssm_alpha3_prediction, G04v2b_spectral_dimension, accounting scripts (R03a_accounting, R03b_accounting). Run time: all < 1 min except R03a (~100 s), R03b/R03c fits (minutes), G04v2b (~8 min). Data: sources/*. Spec and caveats per experiment: FINDINGS.md, experiments/R03_spec.md.

## 14. What would change the picture
A modular/structural model with strictly fewer parameters than dimensionless observables that predicts delta_CP, Sum m_nu (and m_bb) BEFORE they are measured; or a BSM threshold with delta beta_lambda(M_Pl)~+1.3e-4 plus a predicted spectrum; or a derivation of n_g/gauge group from a structure that also fixes something measurable.

## Process notes
Delegation: sonnet(medium) wrote modular_a4.py, a4_lepton_model.py, R03b_seesaw_fit.py, modular_s4.py, R03c_s4_models.py; haiku(high) extracted data/equations (neutrino data, Litim–Sannino betas, SM RGEs 1-3 loop). All delegated results were independently re-verified by the coordinator before use; two coordinator errors were caught by the agents/tests (wrong eta formula in brief; mis-calibrated control threshold in R05a). See LOG.md.

## Phase 2 additions (2026-12-14/15)
- D1 census (experiments/census_modular.py): 186 Weinberg-operator lepton models (A4 148, S4 38). Stage 1 (19 models, tau only, P=2): 0 survivors, min chi2 274 (S4), driven by s12^2~0.49. Controls: 2.5% of random targets fitted by any model. Classification for this sub-grammar: SEARCH_SPACE_EXHAUSTED. Not covered: 24 n_nu=3 models (need a generalised-CP basis), A5, see-saw, doublet/triplet e^c.
- R03c Model I falsification survives the Y1<->Y2 transcription swap found by the census agent.
- N01 'simple numbers' test: no excess over null. N02 Koide Q=2/3 for charged leptons: null p~1e-5 but post hoc; fails for quarks and (N03) for neutrinos (Q<=0.58); natural Z3 form sqrt(m_i)=M[1+sqrt2 cos(theta+2 pi i/3)], theta=2/9.
- F01a: NPA level-1 reproduces Tsirelson 2*sqrt2 (error 7e-8); information-causality part not run.
- D2: rewards now script-computed (scoring.py).
- Classification unchanged: unresolved; no SEED candidate.

## Phase 3 additions (2026-12-15) — 'are the constants linked?'
Classification unchanged: UNRESOLVED, no SEED candidate. Summary of the map after phase 3:
- Neutrino sector, minimal modular A4/S4 grammar (Weinberg + A4 see-saw): P=2 (tau only) fails (chi2>=274, s12^2~0.49); P=3-4 (gCP, see-saw P=3, Weinberg P=4) FITS NuFIT but also fits 70-100% of random targets in the NuFIT box => no evidential weight (D1 stages 1-4, census_modular/census_seesaw, 186+12 models).
- Cross-sector link lepton->quark via a common tau with n_i=1 rows: quark CKM unreachable (0/599 pairs, best chi2 5224, K1.3a); literature unified models use 14-16 parameters for 22 observables and the best joint fit in them is poor (chi2 20.3 / 4 dof for Model A).
- Asymptotic-safety Higgs criticality: falsified at the natural scale (29 sigma); with a free transition scale k_tr~4e17 GeV and alpha_s nuisance chi2 3.4-8.8 (1 dof): not excluded, not predicted (K2.2, K2.2b).
- Numerology (N01 simple forms; N02-N04 Koide): no excess over null; Koide Q=2/3 charged leptons is post-hoc (look-elsewhere p ~ 3e-3, driven by tau-mass precision), fails for quarks and neutrinos.
- GUT down-quark/lepton mass relations (N05/N05b): consistent at 20% theory error; one-common-factor hypothesis post hoc, weak (p 0.15%-10% depending on null window).
- Validation achieved: pipeline reproduces published W2 (1e-4) and see-saw S2 (7.6e-5); inputs double-extracted (quark data 37/37, benchmarks 33/33); adversarial review (12 findings) accepted and answered in FINDINGS.
- Predictions archived for future tests (not evidence): see-saw kL=2 best points: IO, Sum m_nu 0.113 eV, m_bb 48 meV, delta 263 deg; see-saw kL=1: NO, Sum 0.067 eV, m_bb~0, delta 207 deg; gCP Weinberg survivors: Sum 0.076-0.42 eV (many ~0.084-0.117).
- What would change the picture: a model with P < N_obs/2 that fits AND fails to fit random targets (neg control < 5%); a measured delta_CP, Sum m_nu or m_bb outside archived ranges; a mechanism predicting k_tr or the common factor in the GUT relations.
