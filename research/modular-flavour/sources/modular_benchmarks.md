# Modular-symmetry benchmarks: Weinberg-operator models with few couplings

Extraction rule: every number below is copied from the PDF text (pdftotext -layout, plus visual rendering of the tables where the text layer was garbled). Anything not in the text is marked NOT FOUND IN TEXT. Values marked "derived" are arithmetic on printed numbers, not paper values.

Sources (arXiv IDs as cited in the papers' reference lists):
- (A) arXiv:1905.11970, Novichkov, Penedo, Petcov, Titov, "Generalised CP symmetry in modular-invariant models of flavour"
- (B) arXiv:1811.04933, Novichkov, Penedo, Petcov, Titov, "Modular S4 models of lepton masses and mixing"
- (C) arXiv:1812.02158, Novichkov, Penedo, Petcov, Titov, "Modular A5 symmetry for flavour model building"
- (D) arXiv:2012.13390, Yao, Lu, Ding, "Modular Invariant A4 Models for Quarks and Leptons with Generalized CP Symmetry"

## Scope notes

- (A) 1905.11970: no Weinberg-operator model and no A4 model. Its only worked example (Sec. 5) is a modular S4 type-I seesaw model. Not used. The A4 paper requested as (D) is therefore arXiv:2012.13390 instead.
- (B) 1811.04933: all fitted models (Sec. 4, Tables 4, 5a-5e, 6, 7) are type-I seesaw models (Sec. 3 "Seesaw Models without Flavons"). Excluded because the request is for no see-saw. Appendix E says the (kΛ,kg)=(0,2) seesaw case reproduces a Weinberg-operator model of Penedo-Petcov arXiv:1806.11040; that paper was not fetched and is outside the requested list.
- (C) 1812.02158: two Weinberg-operator models with few couplings (A5). Included as C-kY2 and C-kY4. Paper states no gCP.
- (D) 2012.13390: Weinberg-operator models W1, W2, W3 (Table 3), each with at most three real coupling constants, with best fits in Table 7. Paper is built on gCP.
- Other checked: arXiv:1812.11289 and arXiv:1808.03012 (A4 modular, Weinberg mentioned) contain no "generalised CP / gCP" text, so not used.

Total models captured: 5 (C-kY2, C-kY4, D-W1, D-W2, D-W3).

---

## Model C-kY2 (paper C, A5, kY=2)

**(1) Citation.** C, Sec. 3 (p. 6-7), Weinberg operator eq. (3.1)-(3.3); kY=2 case Sec. 3.1 (p. 7); mass matrices eq. (3.5) for rho_L ~ 3 and eq. (3.6) for rho_L ~ 30; best point text and eq. (3.7) (p. 8).

**(2) Group, irreps, weights.**
- Group: Gamma_5 ~ A5.
- L (lepton doublets): A5 triplet, rho_L ~ 3 or 3' (text: "30"), modular weight -kL with kL = 1 (since kY = 2kL = 2).
- Hu: A5 singlet (rho_u ~ 1), weight k_u = 0.
- e^c: NOT FOUND IN TEXT. Charged-lepton mass matrix is assumed diagonal (Sec. 3). Sec. 3.3 (p. 11) gives a separate weight-4 option (E^c L) but not for this model.

**(3) Weinberg term and couplings.**
- Weinberg term: W ⊃ (g/Λ)(L Hu L Hu Y)_1, with Y a modular multiplet of weight kY = 2kL. kY = 2 forms: Y3, Y3', Y5 (p. 7).
- Number of neutrino coupling constants: 1 (overall factor v_u^2 g/Λ).
- Real or complex: the single coupling g is not reported as real or complex; the only parameter besides the overall factor is tau. gCP: NOT USED (paper does not impose gCP).

**(4) Best fit (rho_L ~ 30 is the reported best point, eq. 3.7, p. 8).**
- tau: <tau> = 0.48 + 0.873 i (verbatim, p. 8). Re = 0.48, Im = 0.873.
- Overall factor: v_u^2 g/Lambda ≃ 0.006339 eV (verbatim).
- Coupling ratios: none (single coupling).
- chi2 or sigma: NOT FOUND IN TEXT. Paper states the sin^2 theta13 value is "many standard deviations away" from its allowed range, and sin^2 theta23 is "slightly outside its 3σ range" (p. 8).
- Predictions, normal ordering (verbatim, eq. 3.7):
  - r = 0.03056
  - Δm^2_21 = 7.427 · 10^-5 eV^2
  - Δm^2_31 = 2.467 · 10^-3 eV^2
  - m1 = 0.02036 eV, m2 = 0.02211 eV, m3 = 0.05368 eV
  - Σ m_i = 0.09616 eV (verbatim)
  - sin^2 theta12 = 0.3252, sin^2 theta13 = 0.1655, sin^2 theta23 = 0.4213
  - delta/pi = 1.498, alpha21/pi = 1.904, alpha31/pi = 1.948
  - m_bb: NOT FOUND IN TEXT
- Ordering: normal (verbatim: "for a spectrum with normal ordering").
- Note: the best point is for rho_L ~ 30. The rho_L ~ 3 matrix (eq. 3.5) has no fit reported.

**(5) Data release.** Text cites "[2, 3]" for the allowed ranges: [2] Capozzi, Lisi, Marrone, Palazzo, arXiv:1804.09678; [3] Esteban, Gonzalez-Garcia, Hernandez-Cabezudo, Maltoni, Schwetz, arXiv:1811.05487. No version or NuFIT release is named in the text.

---

## Model C-kY4 (paper C, A5, kY=4)

**(1) Citation.** C, Sec. 3.2 (p. 8-10): eq. (3.8) for rho_L ~ 3, eq. (3.9) for rho_L ~ 3' (text "30"), best point eq. (3.11) (p. 9), predictions eq. (3.12) (p. 10), correlations Fig. 2 (p. 10).

**(2) Group, irreps, weights.**
- Group: Gamma_5 ~ A5.
- L: A5 triplet rho_L ~ 3 or 30, weight -kL with kL = 2 (kY = 4).
- Hu: A5 singlet, weight 0.
- Weinberg forms: weight-4 forms Y1^(4), Y5,1^(4), Y5,2^(4) (text, p. 8: "one can form singlets by using Y1, Y5,1 or Y5,2"); the decomposition of L2 is 1 ⊕ 5.
- e^c: alternative charged-lepton option in Sec. 3.2 (p. 10-11): E^c L with rho_{E^c} = rho_L, weight-4 forms, mass matrix eq. (3.13). Main e^c irreps for the neutrino fit: NOT FOUND IN TEXT (charged-lepton matrix assumed diagonal).

**(3) Weinberg term and couplings.**
- Weinberg term with kY = 4 = 2kL.
- Number of neutrino coupling constants: 3 (g1, g2, g3); 5 real parameters after rephasing: 2v_u^2 g1/Λ, Re(g2/g1), Im(g2/g1), Re(g3/g1), Im(g3/g1) (verbatim, p. 9).
- Real or complex: complex (g2/g1 and g3/g1 complex at the best point). gCP: NOT USED.

**(4) Best fit.**
- tau: fixed at <tau> = i (text: "keeping <tau> = i", p. 9-10). Not fitted; no tau uncertainty given.
- 2 v_u^2 g1 / Λ ≃ 0.005104 eV (verbatim, eq. 3.11).
- Coupling ratios (verbatim, eq. 3.11): g2/g1 = -0.2205 - 0.1576 i; g3/g1 = 0.0246 - 0.0421 i.
- chi2 or sigma: "consistent with the neutrino oscillation data at 1.7σ level" (verbatim, p. 9). Numerical chi2 value: NOT FOUND IN TEXT.
- Predictions, normal ordering (verbatim, eq. 3.12, p. 10):
  - r = 0.03
  - Δm^2_21 = 7.399 · 10^-5 eV^2, Δm^2_31 = 2.489 · 10^-3 eV^2
  - m1 = 0.0416 eV, m2 = 0.04248 eV, m3 = 0.06496 eV
  - Σ m_i = 0.149 eV (verbatim)
  - |<m>| = 0.04174 eV (verbatim; the text's effective Majorana mass for 0νββ, reported as m_bb equivalent)
  - sin^2 theta12 = 0.2824, sin^2 theta13 = 0.02136, sin^2 theta23 = 0.5504
  - delta/pi = 1.315, alpha21/pi = 1.978, alpha31/pi = 0.9312
- Ordering: normal (verbatim).
- Correlations (Fig. 2, p. 10): sin^2 theta12 vs sin^2 theta13, and sin^2 theta23 vs delta, near the best point; no numerical fit ranges in text.

**(5) Data release.** Same as C-kY2: refs [2] arXiv:1804.09678 and [3] arXiv:1811.05487 ("experimentally allowed range [2, 3]", p. 9). No NuFIT version named.

---

## Model D-W1 (paper D, A4, kL = 1, charged-lepton model D1)

**(1) Citation.** D (arXiv:2012.13390), Weinberg superpotential eq. (43) (p. 9); neutrino matrix eq. (44) (p. 10); neutrino model W1 in Table 3 (p. 11); charged-lepton model D1 in Table 6 (p. 13); best-fit row "D1-W1" in Table 7 (p. 15).

**(2) Group, irreps, weights.**
- Group: Gamma_3 ~ A4.
- L: A4 triplet 3, modular weight kL = 1 (Table 3, column "k_L, k_Nc" = "1, —").
- Hu: weight vanishing (text p. 9: "the modular weight of Higgs field Hu is assumed to be vanishing").
- E^c_i: 1^{l_i}, with (l1, l2, l3) = (1, 2, 2) (Table 6, p. 13). Text (p. 12): l_i = 0, 1, 2 with 1^0 ≡ 1, 1^1 ≡ 1', 1^2 ≡ 1''.
- E^c weights (Table 6 column k'_{E^c_i}, which the caption defines as k_{E^c_i} + k_L): (4, 6, 8). Derived k_{E^c_i} = k' - kL: (3, 5, 7).

**(3) Weinberg term and couplings.**
- Weinberg term weight 2kL = 2; forms: Y3^(2) (Table 3, W1 row, p. 11).
- Number of neutrino coupling constants: 1 (g_ν; Table 3 W1 row).
- Real or complex: real (gCP; Sec. 1 of D: "invariance under gCP would require all coupling constants real"; fitted ratios in Table 7 are real). Tau complex.

**(4) Best fit (Table 7, p. 15; NO).**
- tau: Re tau = 0.05389, Im tau = 2.66993 (verbatim).
- Charged-lepton parameters (verbatim): beta_e,1/alpha_e = 2.29253×10^3; beta_e,2/alpha_e = 4.22108×10^4; gamma_e,1/alpha_e = 1.21762×10^3; gamma_e,2/alpha_e = 2.91946×10^4; alpha_e v_d/MeV = 3.35046.
- Neutrino parameter (verbatim): (v_u^2/Λ)/meV = 28.48955. Coupling ratios: none.
- chi2 or sigma: NOT FOUND IN TEXT for this model (Table 7 has no chi2; text gives only "206 models are consistent with the experimental data at 1σ level" over all 360 models, p. 13).
- Predictions (verbatim, Table 7, NO):
  - sin^2 theta12 = 0.33989, sin^2 theta13 = 0.02244, sin^2 theta23 = 0.53179
  - delta_CP/pi = 1.11139
  - m_e/m_mu = 0.00474, m_mu/m_tau = 0.05853
  - Δm^2_21/Δm^2_31 = 0.02989
  - alpha21/pi = 1.06921, alpha31/pi = 0.14655
  - m1 = 27.84586 meV, m2 = 29.14261 meV, m3 = 56.98847 meV
  - m_bb = 10.04516 meV
  - Sum m_i: NOT FOUND IN TEXT (derived from printed m_i: 113.97694 meV)
- Ordering: normal (Table 7 caption: "under the assumption of NO neutrino masses").

**(5) Data release.** Text p. 10 and p. 13: "From the NuFIT v5.0 with Super-Kamiokanda atmospheric data [61]"; [61] = Esteban, Gonzalez-Garcia, Maltoni, Schwetz, Zhou, arXiv:2007.14792. Charged-lepton ratios from [62] = Antusch, Maurer, arXiv:1306.6879 (eq. 49, p. 11).

---

## Model D-W2 (paper D, A4, kL = 2, charged-lepton model D2)

**(1) Citation.** D (arXiv:2012.13390), eq. (43)-(44), Table 3 W2 row (p. 11), charged-lepton model D2 (Table 6, p. 13), best-fit row "D2-W2" (Table 7, p. 15). The paper says this model "corresponds to" the 8-parameter model of its ref. [29] (p. 13).

**(2) Group, irreps, weights.**
- Group: A4.
- L: A4 triplet 3, kL = 2.
- Hu: weight 0.
- E^c_i: 1^{l_i}, (l1, l2, l3) = (0, 2, 1) (Table 6).
- E^c weights k'_{E^c_i} = (2, 2, 2) (Table 6); derived k_{E^c_i} = k' - kL = (0, 0, 0).

**(3) Weinberg term and couplings.**
- Weinberg term weight 2kL = 4. Forms from Table 3: Y3^(4) (matrix coefficient structure), Y1^(4), Y1'^(4).
- Number of neutrino coupling constants: 3: g1ν (multiplying the 3 structure), g2ν (multiplying Y1^(4) with matrix [[1,0,0],[0,0,1],[0,1,0]]), g3ν (multiplying Y1'^(4) with matrix [[0,0,1],[0,1,0],[1,0,0]]) (Table 3, verified visually at p. 11).
- Real or complex: real ratios reported in Table 7 (gCP); tau complex.

**(4) Best fit (Table 7, p. 15; NO).**
- tau: Re tau = 0.06026, Im tau = 1.01109 (verbatim).
- Charged-lepton parameters: beta_e/alpha_e = 51.55285; gamma_e/alpha_e = 765.43156; alpha_e v_d/MeV = 1.32754.
- Neutrino parameters (verbatim): g2ν/g1ν = 14.03290; g3ν/g1ν = 1.14817; (g1ν v_u^2/Λ)/meV = 3.51922.
- chi2 or sigma: NOT FOUND IN TEXT for this model.
- Predictions (verbatim, Table 7, NO):
  - sin^2 theta12 = 0.30933, sin^2 theta13 = 0.02242, sin^2 theta23 = 0.52707
  - delta_CP/pi = 1.09701
  - m_e/m_mu = 0.00474, m_mu/m_tau = 0.05857
  - Δm^2_21/Δm^2_31 = 0.02906
  - alpha21/pi = 0.00931, alpha31/pi = 1.00870
  - m1 = 63.29939 meV, m2 = 63.88046 meV, m3 = 80.93137 meV
  - m_bb = 60.55211 meV
  - Sum m_i: NOT FOUND IN TEXT (derived from printed m_i: 208.11122 meV)
- Ordering: normal.

**(5) Data release.** As D-W1 (NuFIT v5.0 [61] arXiv:2007.14792; charged-lepton masses [62] arXiv:1306.6879).

---

## Model D-W3 (paper D, A4, kL = 3, charged-lepton model D3)

**(1) Citation.** D (arXiv:2012.13390), eq. (43)-(44), Table 3 W3 row (p. 11), charged-lepton model D3 (Table 6, p. 13), best-fit row "D3-W3" (Table 7, p. 15).

**(2) Group, irreps, weights.**
- Group: A4.
- L: A4 triplet 3, kL = 3.
- Hu: weight 0.
- E^c_i: 1^{l_i}, (l1, l2, l3) = (0, 1, 2) (Table 6).
- E^c weights k'_{E^c_i} = (2, 4, 4) (Table 6); derived k_{E^c_i} = k' - kL = (-1, 1, 1).

**(3) Weinberg term and couplings.**
- Weinberg term weight 2kL = 6. Forms (Table 3, W3 row): Y_{3I}^(6), Y_{3II}^(6) (two weight-6 triplets) and Y_1^(6).
- Number of neutrino coupling constants: 3 (g1ν on Y_{3I}^(6), g2ν on Y_{3II}^(6), g3ν on Y_1^(6)).
- Real or complex: real ratios reported in Table 7 (gCP); tau complex.

**(4) Best fit (Table 7, p. 15; NO).**
- tau: Re tau = 0.01908, Im tau = 1.02906 (verbatim).
- Charged-lepton parameters: beta_e/alpha_e = 15.57674; gamma_e/alpha_e = 0.03590; alpha_e v_d/MeV = 60.61083.
- Neutrino parameters: g2ν/g1ν = -0.30519; g3ν/g1ν = 7.97382; (g1ν v_u^2/Λ)/meV = 12.59531.
- chi2 or sigma: NOT FOUND IN TEXT for this model.
- Predictions (verbatim, Table 7, NO):
  - sin^2 theta12 = 0.30895, sin^2 theta13 = 0.02234, sin^2 theta23 = 0.55798
  - delta_CP/pi = 1.24021
  - m_e/m_mu = 0.00474, m_mu/m_tau = 0.05857
  - Δm^2_21/Δm^2_31 = 0.02917
  - alpha21/pi = 0.14358, alpha31/pi = 1.41214
  - m1 = 18.10917 meV, m2 = 20.04600 meV, m3 = 53.49454 meV
  - m_bb = 16.76825 meV
  - Sum m_i: NOT FOUND IN TEXT (derived from printed m_i: 91.64971 meV)
- Ordering: normal.

**(5) Data release.** As D-W1.

---

## Fields not found in text (summary)

- chi2 / sigma for every model: NOT FOUND IN TEXT for C-kY2, C-kY4 (numeric), D-W1, D-W2, D-W3 (Table 5 chi2 values are for seesaw models S2 only).
- m_bb for C-kY2: NOT FOUND IN TEXT.
- Sum m_i for D-W1..W3: NOT FOUND IN TEXT (derived sums above are not paper values).
- e^c irreps for C-kY2 and C-kY4 (neutrino fit): NOT FOUND IN TEXT.
- tau uncertainties for C-kY2 and C-kY4: NOT FOUND IN TEXT (C-kY4 tau fixed at i).

## Completeness

- C-kY2: items (1), (3), (4) [except chi2/m_bb], (5) complete; item (2) partial (e^c NOT FOUND).
- C-kY4: items (1), (3), (4) [except chi2 numeric], (5) complete; item (2) partial (e^c NOT FOUND); tau not fitted.
- D-W1, D-W2, D-W3: items (1), (2), (3), (5) complete; item (4) complete except chi2 and Sum m (NOT FOUND).
