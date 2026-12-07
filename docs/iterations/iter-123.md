# Iteration 123 plan (2026-12-07): scale sensitivity table

Branch B of [`../plan-tree.md`](../plan-tree.md), the last untouched candidate of the synthesis (candidate 5). This plan is committed **before** any sensitivity is computed. The work is analytic bookkeeping: it produces a table of exponents from formulas that are stated here, not a statistical test. It enters no finding (rule 16 of `methodology.md`: nothing in it uses information from outside the repository's own formulas).

## 1. Question

Iteration 118 gave a picture: most of the 32 free pure numbers decouple from what we see at atomic, nuclear and stellar scales, which is controlled by a handful (alpha, the electron mass, the strong coupling, the weak scale). This iteration makes that picture a table. For a list of 22 observables from the atom to the cosmos, how many of the 32 inputs does each depend on (exponent of absolute value above 0.1), and how many inputs does no observable of the list depend on?

## 2. Inputs (the 32 pure numbers of `experiments/2026-12-07-analysis120/budget.py`) and the unit

The unit is the Planck mass M_Pl = 1.2209e19 GeV (the 33rd input). Parametrisation, fixed now: alpha (low-energy), y_e = sqrt2 m_e / v, sin^2 theta_W, alpha_s(M_Z), m_mu / m_e, m_tau / m_e, the Yukawa couplings y_u, y_d, y_s, y_c, y_b, y_t (y = sqrt2 m / v), the four CKM numbers (s12, s23, s13, delta), m_H / v, theta_QCD, the lightest neutrino mass over v, the two squared-mass differences over v^2, the four PMNS numbers, v / M_Pl, the vacuum energy rho_Lambda / M_Pl^4, Omega_b h^2, Omega_c h^2, tau, A_s, n_s. Reference values are the ones of iterations 114 and 118 (CODATA 2022, PDG 2024, Planck 2018; values typed from memory are marked (m) in the script).

## 3. Observables (the list is my choice; it decides which inputs come out silent)

All in units of M_Pl, as functions of the inputs. Coefficients that do not affect an exponent are left out; those that do are marked (m) and are the ones of iteration 114 or textbook values.

| # | observable | formula | status |
|---|---|---|---|
| 1 | hydrogen binding energy | alpha^2 m_e / 2 | exact; checked against the Rydberg constant |
| 2 | Bohr radius | 1 / (alpha m_e) | exact; checked against CODATA |
| 3 | fine-structure scale | alpha^4 m_e | exact |
| 4 | hydrogen hyperfine splitting | alpha^4 m_e^2 / m_p (g_p fixed) | scaling; g_p's own dependence neglected (m) |
| 5 | molecular vibration energy | E_H (m_e / m_p)^(1/2) | scaling |
| 6 | molecular rotation energy | E_H (m_e / m_p) | scaling |
| 7 | largest atom before the Dirac equation fails | 1 / alpha | exact |
| 8 | proton mass | kappa Lambda_3 (m_u + m_d)^0.05 m_s^0.03, with Lambda from one-loop running and decoupling (section 4) | one loop; sigma-term fractions 0.05 and 0.03 (m) |
| 9 | pion mass | sqrt((m_u + m_d) Lambda_3) | Gell-Mann, Oakes and Renner (m) |
| 10 | neutron minus proton mass | 1.004 (m_d - m_u) - 0.1461 alpha m_p | the linear split of iteration 114 (m): 2.52 MeV quark part, -1.00 MeV electromagnetic part |
| 11 | electron-capture margin of hydrogen | observable 10 minus m_e (positive means hydrogen is stable) | as 10 |
| 12 | neutron decay rate | G_F^2 |V_ud|^2 (observable 10)^5, G_F = 1 / (sqrt2 v^2), g_A fixed (m) | scaling |
| 13 | helium fraction, crude | Y = 2 r / (1 + r), r = exp(- (observable 10) / T_f), T_f = k (G_F^2 M_Pl)^(-1/3) with k set to 0.8 MeV at the reference (m) | crude: no neutron decay before nucleosynthesis |
| 14 | Chandrasekhar mass | M_Pl^3 / m_p^2 | scaling |
| 15 | Higgs mass | (m_H / v) v | exact |
| 16 | W mass | (v / 2) sqrt(4 pi alpha) / sin theta_W | tree level |
| 17 | vacuum energy in proton units | rho_Lambda / m_p^4 | exact |
| 18 | dark to baryonic matter | Omega_c / Omega_b | exact |
| 19 | amplitude of density fluctuations | sqrt(A_s) | scaling |
| 20 | electron to proton mass ratio | m_e / m_p | exact given 8 |
| 21 | muon decay rate | G_F^2 m_mu^5 / (192 pi^3) | exact at tree level |
| 22 | tau leptonic decay rate | G_F^2 m_tau^5 / (192 pi^3) | exact at tree level |

**Excluded, with reason:** the deuteron and heavy nuclei (no closed form from memory; the liquid-drop limit failed its own sanity gate in iteration 114); star lifetimes and the minimum star mass (I cannot state the exponents of alpha and of the mass ratio with confidence); hadronic flavour observables (need lattice inputs absent from the repository).

## 4. Running and decoupling used in observable 8 (one loop)

M_Z = (v / 2) sqrt(4 pi alpha) / (sin theta_W cos theta_W); Lambda_5 = M_Z exp(- 2 pi / (b_5 alpha_s)), b_5 = 23/3; matching at the b and c quark masses: Lambda_(n-1) = Lambda_n (m_Q / Lambda_n)^(2 / (3 b_(n-1))), b_4 = 25/3, b_3 = 9. The 1/b-th power law is textbook; the matching at m_Q = the running mass is the usual one-loop choice (m).

## 5. Measure

For each observable O and input x: e = d ln O / d ln x at the reference, computed exactly with sympy and evaluated numerically. An input **matters** for an observable if |e| > 0.1; **silent** if no observable of the list has |e| > 0.1. Rank of the 22 by 32 matrix by singular values (relative tolerance 1e-9), and the **effective rank** after setting every entry with |e| <= 0.1 to zero. Rank, unlike the silent set, does not depend on the choice of inputs (a change of variables among the inputs leaves it unchanged); the number of directions in input space that no observable feels is 32 minus the rank.

## 6. Gates, written now

| gate | rule | meaning of failing |
|---|---|---|
| **B1** | no observable depends on more than 8 inputs | the decoupling picture of iteration 118 is wrong for the observable that exceeds 8 |
| **B3** | at least 18 inputs are silent | fewer silent inputs than the picture predicts; the busy ones are listed |
| **C1** | every formula expressible in the registry's dimensions (observables 1 to 4, 7, 14, 21, 22 with c, hbar and G restored) passes `seed.dimcheck.dimension_of` | the formula is wrong |
| **C2** | observable 1 against the CODATA Rydberg energy and observable 2 against the Bohr radius, each within 1e-3 | the code is wrong (the difference is the reduced-mass correction, 5e-4) |
| **C3** | the proton mass has |e| > 1 for alpha_s and |e| <= 0.1 for every quark Yukawa | the known case "the proton mass is the strong coupling, not the quark masses" does not come out |
| **C4** | observable 10: e > 0 for y_d, e < 0 for y_u and for alpha | the known case "the quark mass difference and the electromagnetic part act in opposite directions" does not come out |
| **C5** | observable 11 reproduces the two thresholds of iteration 114: hydrogen becomes unstable at alpha times 2.01 (tolerance 0.02) and at a quark-mass difference times 0.60 (tolerance 0.02) | the code does not reproduce iteration 114 (this checks the code and the shared coefficients, not the physics) |

If a control (C1 to C5) fails, the table is not read and the failure is the result of the iteration.

## 7. Reading rule

- B1 and B3 met: for this list of observables the dependence is concentrated on the inputs named in the table, and the others are silent at these scales. This is a statement about the list, not about physics, and says so.
- B1 not met: the picture fails for the named observable(s).
- B3 not met: the count of silent inputs is reported with the busy ones, and the picture is weaker than stated.
- The same counts at thresholds 0.03 and 0.3 are reported as sensitivity of the reading, not gated; entries between 0.05 and 0.2 are listed as borderline.
- No entry in `findings/` in any case.

## 8. Revision 1 (before any computation; reason: an external review of the plan, 2026-12-07)

1. **Reference point.** Every exponent is a derivative at the reference values of section 2, with all other inputs held at their reference values, for observables expressed in units of M_Pl. A local table, not a statement about large changes.
2. **Stability is not read through a logarithmic derivative.** Observable 11 (the electron-capture margin of hydrogen) changes sign at its threshold, where d ln O / d ln x is not a useful measure. It stays in the exponent table (the reference margin is 1.01 MeV, far from zero) but the stability question is answered by a separate **margin table**: the margin and its sign on both sides of the threshold along two axes (a multiple of alpha, a multiple of m_d - m_u, others fixed), with the threshold position, computed as in iteration 114 (control C5). The literature point of comparison is the lattice calculation of Borsányi et al. (Science 347, 1452, 2015); a press comment attributes to its authors that hydrogen would collapse by electron capture at roughly twice the alpha; the published boundary itself was not retrieved and the comparison is coarse. The number 0.7823 MeV of the earlier reports is a margin at the real values, not a boundary.
3. **Largest atom.** Observable 7 is relabelled **"point-nucleus Dirac limit 1/alpha"** (exponent -1 in alpha). For a finite nucleus the electron threshold is near Z = 170 to 173 according to the literature (per search summaries of arXiv 2301.02553 and related papers, not read in full); its dependence on alpha and the nuclear size is not derived here, so no exponent is computed for it. Nuclear stability is separate physics and is not in the list (the liquid-drop limit failed its sanity gate in iteration 114).
4. **Deuteron binding** (2.2246 MeV at the real values) has no closed form here and no sensitivity is computed.
5. **Control C5** reproduces iteration 114's own numbers; it checks the code, and the coefficients are the same typed-from-memory ones, so it does not check the physics. Said once more here because the review asked.

## 9. Limits written now

The list of observables is my choice and decides the silent set; the exponents depend on the parametrisation (inputs defined at M_Z rather than at M_Pl), the rank does not; coefficients marked (m) are from memory and the near-cancellation in the neutron-proton difference amplifies their errors (the formula gives 1.52 MeV against 1.293 measured); the running is one loop; the exponents are local and do not say what happens across a threshold, except for the two thresholds of control C5; the cosmological observables are few and the neutrino sector is absent from the list by construction.
