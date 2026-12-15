# Quark + lepton modular-flavour benchmarks (single modulus tau)

Verbatim extraction from the arXiv PDFs. Numbers copied from pdftotext output and checked against rendered page images where symbols were ambiguous. "PDF p.N" = page index of the PDF file (for 2409.15823 the printed page is PDF p.N-1). Text marked NOT FOUND IN TEXT was searched for and is absent. Items marked "(derived)" are my arithmetic from the paper's own lists, not statements of the paper.

## 0. Scope and ID check

- The IDs suggested in the brief do not match the topic:
  - arXiv:1907.04716 = Okada, Orikasa, "Modular S3 symmetric radiative seesaw model" (abstract: one-loop radiative seesaw, dark matter, LFV; no quark sector). Not used.
  - arXiv:2006.03058 = Novichkov, Penedo, Petcov, "Double Cover of Modular S4 for Flavour Model Building" (abstract: formalism for S4' = S4^0 and its modular forms; no quark-lepton model in the abstract). Not used.
- "Liu-Yao-Ding double covers of A4" was not found in the arXiv API search. The Liu-Yao-Ding paper found is arXiv:2006.10722 (S4^0).
- S3 and A5 quark-lepton unified models with one tau were not found. The S3 search hits were quark-only by title (e.g. arXiv:2611.16545, arXiv:2609.03204); not opened.
- Candidates considered and not selected (limit of 3): arXiv:2005.00775 (Okada, Tanimoto, A4 "common modulus tau"). It is a genuine common-tau A4 quark+lepton study, but it has no chi2, quark masses are fitted with CKM and delta_CP inputs, and the paper's own parameter list gives about 21 real parameters (derived). arXiv:2212.07245 (Bene, Okada, Orikasa, A4 double cover) was not opened.

Selected: Model A = arXiv:2409.15823; Model B = arXiv:2012.13390; Model C = arXiv:2006.10722.
Note: the 2O group of Model A is the "modular binary octahedral" group (ref. [92] of 2409.15823, PDF p.35). Liu-Yao-Ding (Model C) state "the SU(2) analogue of S4 is the binary octahedral group" (PDF p.3). Models A and C therefore share the same finite group, with different field assignments.

## 1. Summary: parameters vs observables (as stated by each paper)

| Model | arXiv | Group | Real free params (paper) | Observables (paper) | Fitted quark quantities | Single tau |
|---|---|---|---|---|---|---|
| A | 2409.15823v2 | 2O (binary octahedral, S4 double cover) | 14 ("6 + 10 - 2 = 14", PDF p.8) | 22 (abstract); 18 enter chi2 (PDF p.9, Eq. 3.5) | yes, chi2 min | yes |
| B | 2012.13390v1 | A4 with generalized CP | 16 ("7 + 11 - 2 = 16", PDF p.18); "14 free real coupling constants and a common complex modulus" (PDF p.24) | 22 "masses and mixing parameters" (PDF p.18) | yes, global fit (3 sigma scan) | yes |
| C | 2006.10722v2 | S4^0 (double cover of S4) | 15 ("thirteen real couplings ... and the complex modulus tau", PDF p.37) | "twenty-two observables" (PDF p.37) | yes, chi2 min (PDF p.25) | yes |

Observable-count caveat (derived): in Model B, Eqs. (48)-(49) list 8 lepton quantities and Eq. (56) lists 8 quark quantities with errors (four mass ratios, three angles, delta_CP). The text (PDF p.16) says the quark sector has "10 observables", including m_t and m_b, which Eq. (56) does not list; PDF p.17 says m_t and m_b are fixed to central values. The text's count of 22 is therefore not reproduced from the listed equations. Model C has the same structure (Eq. 85, PDF p.25). Model A's counts are consistent: 8 lepton + 10 quark = 18 in chi2 (Table 3 lists the same 18).

---

## 2. Model A: Ding, Lisi, Marrone, arXiv:2409.15823v2

Title: "Interplay and Correlations Between Quark and Lepton Observables in Modular Symmetry Models" (G.-J. Ding, E. Lisi, A. Marrone).
Model: Sec. 2, Eqs. (2.1)-(2.8), PDF p.6-8. Fit: Sec. 3, Eqs. (3.1)-(3.11), Tables 1-4, PDF p.8-14.

**(2) Group, irreps, modular weights**
- Group: 2O. Quoted: "based on 2O flavour symmetry" (abstract).
- Lepton fields (Eq. 2.1, PDF p.6): "L ~ 3, E^c_D = (e^c, mu^c) ~ 2̂' , tau^c ~ 1', N^c ~ 3, k_L = -1, k_{E^c_D} = 6, k_{tau^c} = 5, k_{N^c} = 1."
  - Note: pdftotext prints "2b′" for the doublet; the rendered page shows a hatted 2 with prime.
- Higgs (PDF p.6): "The Higgs fields H_u and H_d are invariant singlets of 2O with zero modular weights."
- Quark fields (Eq. 2.6, PDF p.7): "Q_D = (Q1, Q2)^T ~ 2, Q3 ~ 1', U^c_D = (u^c, c^c) ~ 2̂', t^c ~ 1', D^c_D = (d^c, s^c) ~ 2, b^c ~ 1'," with "k_{Q_D} = 3 - k_{U^c_D} = k_{Q3} = 6 - k_{t^c} = 6 - k_{D^c_D} = -k_{b^c}."
- Quark superpotential (Eq. 2.7, PDF p.7): W_u = g1u (U^c_D Q_D)_{4b} Y^(3)_{4b} H_u + g2u (t^c Q_D)_2 Y^(6)_2 H_u + g3u (t^c Q3)_1 Y^(6)_1 H_u; W_d = g1d (D^c_D Q_D)_1 Y^(6)_1 H_d + g2d (D^c_D Q_D)_{1'} Y^(6)_{1'} H_d + g3d (D^c_D Q_D)_2 Y^(6)_2 H_d + g4d (D^c_D Q3)_2 Y^(6)_2 H_d + g5d (b^c Q3)_1 H_d.
- Lepton superpotential (Eq. 2.2, PDF p.6): W_E = g1E (E^c_D L)_{2̂'} Y^(5)_{2̂'} H_d + g2E (E^c_D L)_{4̂} Y^(5)_{4̂} H_d + g3E (tau^c L)_{3'} Y^(4)_{3'} H_d; W_nu = g H_u (N^c L)_1 + Lambda (N^c N^c)_2 Y^(2)_2.

**(3) Parameter count and observables**
- "The total number of real free parameters is 6 + 10 - 2 = 14. Thus this model is very predictive, since it uses 14 real free parameters to describe the 22 masses and mixing parameters of quarks and leptons." (PDF p.8)
- Lepton sector: 6 real (tau + 4 real, Eq. 3.1). Quark sector: "the model has 8 real parameters: g1u, g2u, g3u ... and g1d, g2d, g3d, g4d, g5d" (PDF p.8).
- "The possible values of the parameters P_i are obtained from the fit to 18 observables" (PDF p.9, Eq. 3.5). "8 observables related to leptons and 10 observables related to quarks." (PDF p.9)
- "We choose not to include the leptonic Dirac phase delta_CP in the fit due to its currently large experimental uncertainty." (PDF p.9)
- Abstract: "22 altogether", "14 real constants", predictions for "the leptonic Dirac CP-violating (CPV) phase (delta_CP), the two Majorana CPV phases (eta1, eta2), the lightest neutrino mass (m1) and the effective neutrino masses probed by beta and neutrinoless double beta decay (m_beta and m_betabeta)".

**(4) Best-fit tau and observables**

Best-fit tau (text PDF p.13; Table 4 PDF p.14):
- Combined: tau = -0.202 + 1.071 i
- Only leptons: -0.192 + 1.083 i
- Only quarks: -0.201 + 1.057 i (quasi-degenerate line of minima; representative point)

Table 3 (PDF p.12), verbatim. Columns: Combined best fit / chi2 breakdown | Leptons only best fit / chi2 | Quarks only best fit / chi2.

| Observable | Combined | chi2 | Leptons only | chi2 | Quarks only | chi2 |
|---|---|---|---|---|---|---|
| sin^2 theta12 | 0.344 | 10.2 | 0.329 | 3.99 | - | - |
| sin^2 theta23 | 0.508 | 0.0714 | 0.506 | 0.0438 | - | - |
| sin^2 theta13 | 0.0231 | 1.41 | 0.0219 | 0.462 | - | - |
| delta m^2 (eV^2) | 7.28e-5 | 0.246 | 7.43e-5 | 0.183 | - | - |
| Delta m^2 (eV^2) | 0.00249 | 0.0636 | 0.00248 | 0.0497 | - | - |
| r_{e mu} | 0.00474 | 2.60e-5 | 0.00474 | 8.18e-6 | - | - |
| r_{mu tau} | 0.0586 | 4.66e-5 | 0.0586 | 4.66e-8 | - | - |
| m_tau (GeV) | 1.29 | 5.52e-8 | 1.29 | 2.94e-9 | - | - |
| min chi2_leptons | 11.94 | | 4.74 | | | |
| theta12^q | 0.227 | 5.68e-4 | - | - | 0.227 | 1.52e-7 |
| theta13^q | 0.00351 | 0.0146 | - | - | 0.00349 | 5.92e-5 |
| theta23^q | 0.0395 | 0.948 | - | - | 0.0402 | 2.32e-7 |
| delta_CP^q | 1.23 | 0.221 | - | - | 1.21 | 1.63e-8 |
| r_uc (= m_u/m_c) | 0.00212 | 0.100 | - | - | 0.00196 | 0.0024 |
| r_ct (= m_c/m_t) | 0.00282 | 2.61e-6 | - | - | 0.00282 | 2.90e-8 |
| r_ds (= m_d/m_s) | 0.0505 | 5.84e-5 | - | - | 0.0505 | 3.08e-8 |
| r_sb (= m_s/m_b) | 0.0209 | 7.12 | - | - | 0.0183 | 2.62e-5 |
| m_b (GeV) | 0.965 | 1.67e-7 | - | - | 0.965 | 1.99e-8 |
| m_t (GeV) | 89.2 | 9.42e-9 | - | - | 89.2 | 9.52e-11 |
| min chi2_quarks | 8.40 | | - | | 0.00248 | |
| min chi2_comb | 20.3 | | | | | |

- Units of delta_CP^q are not printed in Table 3; Table 2 uses degrees (69.21 deg). The values 1.23 / 1.21 are presumably radians, which the text does not state.
- Text PDF p.13: "two observables, sin^2 theta12 and r_sb, are fitted slightly worse, deviating from the experimental values by approximately 3.2 sigma and 2.7 sigma, respectively."
- Quark-only text (PDF p.11): "the ten quark observables are perfectly reproduced by the model. The extremely low value of the chi2 (of O(10^-3))..."
- Table 4 (PDF p.14), combined column (quark-only and lepton-only columns in the paper): Re(tau) -0.202; Im(tau) 1.071; g1E vd (MeV) 0.0707; g2E/g1E 0.698; g3E/g1E 86.4; g v_u/sqrt(Lambda) (sqrt(eV)) 0.174; g1u vu (GeV) 0.586; g2u/g1u 121.9; g3u/g1u 0.487; g1d vd (GeV) 0.290; g2d/g1d 45.1; g3d/g1d 1.16; g4d/g1d 0.0132; g5d/g1d 0.00361. Quark-only column: 0.578; 121.1; 0.441; 0.330; 38.8; 0.870; 0.0101; 0.00277. Lepton-only column: 0.0714; 0.716; 87.7; 0.171.

**(5) Predicted or fitted**
- Quark masses and CKM parameters are fitted. The joint fit minimises chi2_comb = chi2_leptons + chi2_quarks (Eqs. 3.7-3.10, PDF p.10-11), with 18 data for 14 parameters.
- Quark-only: 10 data, 10 parameters, "perfectly reproduced" (PDF p.11).
- Lepton delta_CP, eta1, eta2, m1, m_beta, m_betabeta are predictions (abstract; PDF p.9 excludes delta_CP^l from the fit).

**(6) Data set and scale**
- Quark data: Table 2 (PDF p.10), GUT scale, see Section 4 below. Caption: "evolved to the GUT scale as calculated in [95], with the SUSY breaking scale M_SUSY = 10 TeV and tan beta = 5". Ref. [95] = S. Antusch, V. Maurer, "Running quark and lepton parameters at various scales", JHEP 11 (2013) 115, arXiv:1306.6879.
- Charged leptons (Eq. 3.6, PDF p.10): "m_tau = 1.293 +- 0.007 GeV, r_{e mu} = m_e/m_mu = 0.00474 +- 0.00004, r_{mu tau} = m_mu/m_tau = 0.0588 +- 0.0005" at the GUT scale (ref. [95]).
- Neutrino data: Table 1 (PDF p.9), from ref. [93] = Capozzi et al., arXiv:2107.00532, "Unfinished fabric of the three neutrino paradigm". sin^2 theta23 = 0.5 adopted ("since the octant ... is currently uncertain"), with 1 sigma = 1/6 of the 3 sigma range. Normal ordering only.
- RG effects on neutrino parameters neglected (PDF p.9).

---

## 3. Model B: Yao, Lu, Ding, arXiv:2012.13390v1

Title: "Modular Invariant A4 Models for Quarks and Leptons with Generalized CP Symmetry" (C.-Y. Yao, J.-N. Lu, G.-J. Ding). Unified model: Sec. 6.1 "Unified model of L7-Q11", PDF p.18-20. Lepton model C13-S2: Sec. 4.3, Table 5 (PDF p.13). Quark model Q11: Sec. 5, Eqs. (51)-(61) (PDF p.15-17).

**(2) Group, irreps, modular weights**
- Group: A4, with generalized CP (gCP); "All coupling constants are real because of the gCP symmetry" (PDF p.18).
- Higgs (PDF p.7): "the Higgs doublets H_u and H_d are assumed to transform as trivial singlet 1 of A4, and their modular weights k_{H_u} and k_{H_d} are zero."
- Lepton fields (Eq. 62, PDF p.18): "L ~ 3, e^c ~ 1', mu^c ~ 1', tau^c ~ 1'', N^c ~ 3, k_L = -1, k_{e^c} = 3, k_{mu^c} = 5, k_{tau^c} = 7, k_{N^c} = 1."
  - pdftotext prints the primes as "10" and "100"; rendered page confirms 1' and 1''.
- Quark fields (Eq. 65, PDF p.19): "Q_L ~ 3, u^c ~ 1, c^c ~ 1, t^c ~ 1, d^c ~ 1, s^c ~ 1', b^c ~ 1', k_{Q_L} = 2 - k_{u^c} = 4 - k_{c^c} = 6 - k_{t^c} = 4 - k_{d^c} = 6 - k_{s^c} = 8 - k_{b^c}."
- Lepton superpotential (Eq. 63, PDF p.18): W_E = alpha_e e^c (L Y^(2)_3)_{1'} H_d + beta_e mu^c (L Y^(4)_3)_{1''} H_d + gamma_{e,1} tau^c (L Y^(6)_{3I})_{1'} H_d + gamma_{e,2} tau^c (L Y^(6)_{3II})_{1'} H_d; W_nu = g^D H_u (N^c L)_1 + g^M Lambda ((N^c N^c)_{3S} Y^(2)_3)_1.
- Quark superpotential (Eq. 66, PDF p.19): W_u = alpha_u u^c (Q_L Y^(2)_3)_1 H_u + beta_u c^c (Q_L Y^(4)_3)_1 H_u + gamma_{u,1} t^c (Q_L Y^(6)_{3I})_1 H_u + gamma_{u,2} t^c (Q_L Y^(6)_{3II})_1 H_u; W_d = alpha_d d^c (Q_L Y^(4)_3)_1 H_d + beta_{d,1} s^c (Q_L Y^(6)_{3I})_{1'} H_d + beta_{d,2} s^c (Q_L Y^(6)_{3II})_{1'} H_d + gamma_{d,1} b^c (Q_L Y^(8)_{3I})_{1'} H_d + gamma_{d,2} b^c (Q_L Y^(8)_{3II})_{1'} H_d.

**(3) Parameter count and observables**
- "the total number of real free parameters is 7 + 11 - 2 = 16. ... it use 16 real free parameters to describe the 22 masses and mixing parameters of quarks and leptons." (PDF p.18)
- Summary (PDF p.24): "We give two predictive examples of quark-lepton unification models in which the 22 masses and mixing parameters of quarks and leptons are described in terms of 14 free real coupling constants and a common complex modulus tau."
- Lepton sector (PDF p.22-23): "We find the minimal phenomenologically viable models for leptons have 7 real free parameters including the real and imaginary parts of tau."
- Quark: "There are totally 10 observables in quark sector, including six quark masses m_{u,c,t}, m_{d,s,b}, three quark mixing angles theta12^q, theta13^q, theta23^q, and one quark CP violation phase delta_CP^q." (PDF p.16)

**(4) Best-fit tau and observables**

Unified best fit (Eq. 68, PDF p.19): tau = -0.17492 + 1.13648 i; beta_e/alpha_e = 0.00500; gamma_{e,1}/alpha_e = 11.54025; gamma_{e,2}/alpha_e = 6.27248; alpha_e vd = 0.06688 MeV; (g^D)^2 vu^2/(g^M Lambda) = 23.94439 meV; beta_u/alpha_u = 462.725; gamma_{u,1}/alpha_u = 7.66928e3; gamma_{u,2}/alpha_u = -1.51202e5; beta_{d,1}/alpha_d = 235.8; beta_{d,2}/alpha_d = 14.197; gamma_{d,1}/alpha_d = 94.9129; gamma_{d,2}/alpha_d = 3.84761; alpha_u vu = 0.00046 GeV; alpha_d vd = 0.00298 GeV.

Predictions at the unified best fit (Eq. 69, PDF p.19), verbatim:
- Lepton: sin theta12^l = 0.33632, sin theta13^l = 0.02164, sin theta23^l = 0.57884, delta_CP^l = 0.98516 pi, alpha21 = 1.05680 pi, alpha31 = 0.14266 pi, m_e/m_mu = 0.00474, m_mu/m_tau = 0.05857, Delta m^2_21 / Delta m^2_31 = 0.03040, m1 = 10.87722 meV, m2 = 13.86412 meV, m3 = 50.48811 meV, sum m_i = 75.22945 meV, m_betabeta = 3.51842 meV.
- Quark: theta12^q = 0.22719, theta13^q = 0.00350, theta23^q = 0.03988, delta_CP^q = 0.38850 pi, m_u/m_c = 0.00166, m_c/m_t = 0.00289, m_d/m_s = 0.04605, m_s/m_b = 0.01837.
- Text (PDF p.19): "We find that all of these observables are predicted to lie in the experimentally preferred 3 sigma ranges."

chi2 for the unified model: NOT FOUND IN TEXT.
- Lepton-only reference point C13-S2 (Table 5, PDF p.13, row C13-S2): Re(tau) = 0.17235; Im(tau) = 1.14019; beta_e/alpha_e = 0.00504; gamma_{e,1}/alpha_e = 11.53723; gamma_{e,2}/alpha_e = 6.32610; alpha_e vd (column header "/MeV") = 67.00833; (g^D)^2 vu^2/(g^M Lambda) (column "/meV") = 23.95954; chi2_min = 9.59010.
- This Table-5 point is not the unified best fit: the real part of tau has the opposite sign and alpha_e vd differs by a factor of about 1000 between the printed units. The text does not reconcile these.
- Predicted lepton values at the C11-20 best fit (Table 5 predictions) are not used here.

**(5) Predicted or fitted**
- The paper says: "we perform a global fit to the experimental data of quark and lepton simultaneously, the best fit values of the input parameters are determined to be ..." (PDF p.19), followed by "The corresponding predictions for masses and mixing parameters of leptons and quarks are given as". Quark and lepton observables enter the global fit, so the quark mass ratios and CKM parameters are fitted, not predicted; the paper's own wording calls the outputs "predictions".

**(6) Data set and scale**
- Quark data (Eq. 56, PDF p.16-17): "mu/mc = (1.9286 +- 0.6017) x 10^-3, mc/mt = (2.8213 +- 0.1195) x 10^-3, md/ms = (5.0523 +- 0.6191) x 10^-2, ms/mb = (1.8241 +- 0.1005) x 10^-2, theta12^q = 0.22736 +- 0.00073, theta13^q = 0.00349 +- 0.00013, theta23^q = 0.04015 +- 0.00064, delta_CP^q/pi = 0.3845 +- 0.0173."
  - "The central values and 1 sigma ranges at GUT scale are taken from Ref. [62] with tan beta = 10 and the SUSY breaking scale M_SUSY = 10 TeV." (PDF p.17). "we use the central value of m_t = 87.4555 GeV and m_b = 0.9682 GeV at GUT scale to determine the overall coefficients." (PDF p.17)
  - Ref. [62] = Antusch, Maurer, arXiv:1306.6879 (listed as JHEP 1311 (2013) 115), PDF p.28 reference list.
- Lepton data (Eq. 48, PDF p.10): "From the NuFIT v5.0 with Super-Kamiokanda atmospheric data [61]": sin^2 theta12 = 0.304 (+0.012 -0.012); sin^2 theta13 = 0.02219 (+0.00062 -0.00063); sin^2 theta23 = 0.573 (+0.016 -0.020); delta_CP^l/pi = 1.0944 (+0.1500 -0.1333); Delta m^2_21 = 7.42 (+0.21 -0.20) x 10^-5 eV^2; Delta m^2_31 = 2.517 (+0.026 -0.028) x 10^-3 eV^2. Ref. [61] = Esteban, Gonzalez-Garcia, Maltoni, Schwetz, Zhou, "The fate of hints".
- Charged-lepton ratios (Eq. 49, PDF p.11): "m_e/m_mu = 0.004737 +- 0.000040, m_mu/m_tau = 0.05857 +- 0.00047" at "the grand unified theory (GUT) scale 2 x 10^16 GeV", from ref. [62]; "m_tau = 1.30234 GeV at GUT scale" (PDF p.11).
- Model B's tan beta = 10 and M_SUSY = 10 TeV (quarks) differ from Model A (tan beta = 5) and Model C (tan beta = 7.5, M_SUSY = 1 TeV).

---

## 4. Model C: Liu, Yao, Ding, arXiv:2006.10722v2

Title: "Modular Invariant Quark and Lepton Models in Double Covering of S4 Modular Group" (X.-G. Liu, C.-Y. Yao, G.-J. Ding). Unified model: Sec. 7, Eqs. (119)-(126), PDF p.36-37. Quark data: Eq. (85), PDF p.25.

**(2) Group, irreps, modular weights**
- Group: S4^0 = S4' (double covering of S4; "the SU(2) analogue of S4 is the binary octahedral group", PDF p.3).
- Higgs (PDF p.12, Table 6 caption PDF p.32): "The Higgs fields H_u, H_d are invariant under S4' with vanishing modular weight."
- Lepton fields (PDF p.36): "the left-handed lepton doublets L and right-handed neutrinos N^c to two triplets 3 of S4', while the right-handed charged leptons E1^c, E2^c and E3^c transform as 1, 1 and 1̂' respectively. We choose the modular weights of lepton fields as k_{N^c} = 0, k_L = 2, k_{E1^c} = 2, k_{E2^c} = 0 and k_{E3^c} = 1."
  - pdftotext prints 1̂' as "1̂0"; render confirms 1̂'.
- Quark fields (PDF p.36): "the left-handed quarks Q are assigned to triplet 3 of S4', u^c, c^c and t^c transform as 1, 1 and 1̂' respectively, down type quarks d^c, s^c, b^c transform as 1', 1̂, 1̂' respectively." Weights: "k_Q = 4 - k_{u^c} = 6 - k_{c^c} = 3 - k_{t^c} = 4 - k_{d^c} = 5 - k_{s^c} = 5 - k_{b^c}."
- Lepton superpotential (Eq. 119, PDF p.36): W_e = alpha_e (E1^c L Y^(4)_3)_1 H_d + beta_e (E2^c L Y^(2)_3)_1 H_d + gamma_e (E3^c L Y^(3)_{3^_})_1 H_d; W_nu = g1 (N^c L Y^(2)_2)_1 H_u + g2 (N^c L Y^(2)_3)_1 H_u + Lambda (N^c N^c)_1.
- Quark superpotential (Eq. 121, PDF p.36): W_u = alpha_u (u^c Q Y^(4)_3)_1 H_u + beta_u (c^c Q Y^(6)_{3,I})_1 H_u + gamma_u (c^c Q Y^(6)_{3,II})_1 H_u + delta_u (t^c Q Y^(3)_{3^_})_1 H_u; W_d = alpha_d (d^c Q Y^(4)_{3'})_1 H_d + beta_d (s^c Q Y^(5)_{3^_',I})_1 H_d + gamma_d (s^c Q Y^(5)_{3^_',II})_1 H_d + delta_d (b^c Q Y^(5)_{3^_})_1 H_d.

**(3) Parameter count and observables**
- "this model predicting twenty-two observables is characterized by fifteen real parameters: thirteen real couplings alpha_{e,u,d}, beta_{e,u,d}, gamma_{e,u,d}, delta_{u,d}, g2/g1, g12 vu^2/Lambda and the complex modulus tau" (PDF p.37, Conclusion).
- Text (PDF p.36): "we find another... After trying many possibilities, we find out a realistic quark-lepton unified model with 15 real free parameters." and "16 real input parameters [33] or more [18,21,35] are required" in other level-3 models.
- Text (PDF p.36): "The parameters alpha_{u,d}, beta_{u,d} and delta_{u,d} can be made real and positive by field redefinition while gamma_u and gamma_d are complex. If we impose CP as symmetry on this model, all couplings are constrained to be real."

**(4) Best-fit tau and observables**

Unified best fit (Eq. 123, PDF p.37): tau = -0.2123 + 1.5201 i. "which is mainly determined by the quark masses and CKM mixing parameters."

Best-fit couplings (Eq. 124, PDF p.37), verbatim: beta_u/alpha_u = 325.6502; gamma_u/alpha_u = 2427.3101; delta_u/alpha_u = 219.3019; alpha_u vu = 2.7758e-5 GeV; beta_d/alpha_d = 466.6990; gamma_d/alpha_d = -234.0473; delta_d/alpha_d = 2.3388; alpha_d vd = 1.72111e-5 GeV; beta_e/alpha_e = 0.0187; gamma_e/alpha_e = 0.1466; g2/g1 = 0.6834; alpha_e vd = 16.8880 MeV; g12 vu^2/Lambda = 0.3043 meV.

Predictions (Eq. 125, PDF p.37), verbatim:
- Quark: theta12^q = 0.22752, theta13^q = 0.003379, theta23^q = 0.038886, delta_CP^q = 75.9958 deg, m_u/m_c = 0.001929, m_c/m_t = 0.002725, m_d/m_s = 0.050345, m_s/m_b = 0.017726.
- Lepton: sin^2 theta12^l = 0.34981, sin^2 theta13^l = 0.02193, sin^2 theta23^l = 0.56393, delta_CP^l = 266.1824 deg, alpha21 = 1.1482 pi, alpha31 = 0.1522 pi, m1 = 3.5269 meV, m2 = 9.2919 meV, m3 = 50.2404 meV, sum m_i = 63.0592 meV, |m_ee| = 2.5480 meV.
- Text (PDF p.37): "the solar mixing angle theta12 and delta_CP are within the 3 sigma experimental region, delta_CP are within the 2 sigma experimental region, and all other observables fall in the 1 sigma ranges." (Superscripts l/q are lost in the extraction; which of the two delta_CP is which is my reading of the printed values, not stated.)

chi2 for the unified model: NOT FOUND IN TEXT. The paper quotes sigma ranges only (text above). Two real parameters (g2/g1, g12 vu^2/Lambda) describe the nine neutrino observables (PDF p.37).

**(5) Predicted or fitted**
- Quarks are fitted: "we search the minimum of the chi2 contributions from quark mass ratios and CKM parameters" (PDF p.25). The charged-lepton masses are reproduced by adjusting alpha_e, beta_e, gamma_e (PDF p.37). Neutrino observables are presented as predictions (PDF p.37).

**(6) Data set and scale**
- Quark data (Eq. 85, PDF p.25): "m_u/m_c = (1.9286 +- 0.6017) x 10^-3, m_c/m_t = (2.7247 +- 0.1200) x 10^-3, m_d/m_s = (5.0528 +- 0.6192) x 10^-2, m_s/m_b = (1.7684 +- 0.0975) x 10^-2, m_t = 89.5335 GeV, m_b = 0.9336 GeV, delta_CP^q = 69.213 deg +- 3.115 deg, theta12^q = 0.22736 +- 0.00073, theta13^q = 0.00338 +- 0.00012, theta23^q = 0.03888 +- 0.00062."
  - "...calculated at the GUT scale from a minimal supersymmetry (SUSY) breaking scenario, with SUSY breaking scale M_SUSY = 1 TeV and tan beta = 7.5, eta_b = 0.09375 [86]" (PDF p.25); "modular invariance breaking scale is around the GUT scale 2 x 10^16 GeV" (PDF p.25).
  - Ref. [86] = Antusch, Maurer, "Running quark and lepton parameters at various scales" (arXiv:1306.6879, per the reference list PDF p.54).
- Lepton data used for the unified fit: NOT FOUND IN TEXT. The lepton-only section cites NuFIT v4.1 "including the atmospheric neutrino" (PDF p.19; ref. [67] = arXiv:1811.05487).

---

## 5. Quark data at the scale used (verbatim from Model A, Table 2)

Source: arXiv:2409.15823v2, Table 2, PDF p.10. Caption verbatim: "The best fit values mu_i and 1 sigma uncertainties of the quark parameters when evolved to the GUT scale as calculated in [95], with the SUSY breaking scale M_SUSY = 10 TeV and tan beta = 5, where the error widths represent 1 sigma intervals."

| Parameter | mu_i +- 1 sigma | Parameter | mu_i +- 1 sigma |
|---|---|---|---|
| m_t / GeV | 89.213 +- 2.219 | m_s / m_b | 0.0182 +- 0.0010 |
| m_u / m_c | 0.00193 +- 0.00060 | theta12^q | 0.2274 +- 0.0007 |
| m_c / m_t | 0.00280 +- 0.00012 | theta13^q | 0.00349 +- 0.00013 |
| m_b / GeV | 0.965 +- 0.011 | theta23^q | 0.0400 +- 0.0006 |
| m_d / m_s | 0.0505 +- 0.0062 | delta_CP^q / deg | 69.21 +- 3.11 |

Scale and reference: GUT scale; tan beta = 5; M_SUSY = 10 TeV; ref. [95] = Antusch, Maurer, arXiv:1306.6879.

Cross-check, other two papers (same authors' group, different inputs; verbatim):
- Model B, Eq. (56), PDF p.16-17: GUT scale, tan beta = 10, M_SUSY = 10 TeV, ref. [62] = arXiv:1306.6879: m_u/m_c = 1.9286 +- 0.6017 (x10^-3); m_c/m_t = 2.8213 +- 0.1195 (x10^-3); m_d/m_s = 5.0523 +- 0.6191 (x10^-2); m_s/m_b = 1.8241 +- 0.1005 (x10^-2); theta12^q = 0.22736 +- 0.00073; theta13^q = 0.00349 +- 0.00013; theta23^q = 0.04015 +- 0.00064; delta_CP^q/pi = 0.3845 +- 0.0173.
- Model C, Eq. (85), PDF p.25: GUT scale, tan beta = 7.5, M_SUSY = 1 TeV, eta_b = 0.09375, ref. [86] = arXiv:1306.6879: m_u/m_c = 1.9286 +- 0.6017 (x10^-3); m_c/m_t = 2.7247 +- 0.1200 (x10^-3); m_d/m_s = 5.0528 +- 0.6192 (x10^-2); m_s/m_b = 1.7684 +- 0.0975 (x10^-2); theta12^q = 0.22736 +- 0.00073; theta13^q = 0.00338 +- 0.00012; theta23^q = 0.03888 +- 0.00062; delta_CP^q = 69.213 deg +- 3.115 deg.

The three inputs differ at the level of the m_c/m_t, theta13, theta23 and delta_CP values, so predictions from one set are not directly comparable with fits to another.

## 6. Open points for the reader

- Chi2 for the unified models: Model A has one (chi2_comb = 20.3, Table 3); Models B and C have none in the text.
- Model A's chi2 uses 18 data for 14 parameters. Model B and Model C report sigma-range scans (3 sigma for B, 1/2/3 sigma for C); neither reports the number of degrees of freedom.
- Model B: C13-S2 Table 5 point vs unified best fit (see Section 3, item 4); the unit of alpha_e vd differs by about 1000 between the printed table and Eq. (68).
- Model A: delta_CP^q unit in Table 3 not printed.
