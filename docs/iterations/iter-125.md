# Iteration 125 plan: a map of the conditions for hydrogen and deuterium (branch H; written before any map is computed)

Reason: an external review proposed it as the best next result. Sources read first (probes 157, 158, 161): Borsányi et al. 2015 (the model of the splitting and its figure 3) and Baeza-Ballesteros et al. 2026 (arXiv 2611.07864, the deuteron against pion mass). Kind: bookkeeping with literature inputs, not a finding. Iteration numbering: this is 125; the closing report and tag are iteration 126.

## 1. Question

For which values of the parameters does matter with hydrogen and deuterium exist? Three answers per point of the map, each with its own status:

1. **Charge of the system, in a chosen theory (derived).** The charge of a proton-plus-electron system follows from the anomaly equations and the Higgs couplings (erratum of iteration 115): zero for every odd N_c. The neutron charge is not fixed once a right-handed neutrino is allowed (charge a along B - L). So: standard assignment: hydrogen 0, deuterium 0; B - L admixture epsilon: 0 and epsilon; L_e - L_mu admixture: epsilon and epsilon. This is a property of the theory, not of the numerical parameters, so it is a column of the table, not an axis.
2. **Hydrogen stable against electron capture (model of Borsányi et al., approximate).** With x = alpha / alpha_phys, y = (m_d - m_u)/(m_d - m_u)_phys, w = m_e / m_e,phys at a fixed QCD scale, mean quark mass fixed: neutron minus proton Delta = 2.52 y - 1.00 x MeV (central values of Table 1 of that paper: QCD part +2.52(17)(24), electromagnetic part -1.00(07)(14)); hydrogen is stable iff Delta > 0.511 w MeV. For Delta < 0 the proton would decay.
3. **Deuteron bound (from the lattice-plus-EFT result).** Bound iff M_pi < M_pi*, with M_pi* = 213(13) MeV (Weinberg) or 228(13) MeV (KSW); in terms of the mean light-quark mass at fixed QCD scale, z = (M_pi / 138 MeV)^2 < z* with z* from these. Only the axis z is covered; the result has no electromagnetism and no isospin breaking, so no dependence on x or y is claimed.

## 2. Inputs read from sources, recorded now

- Figure 3 of Borsányi et al., by eye (probe 161): the inverse beta decay boundary in y at x = 0, 1, 2 is about 0.24, 0.67, 1.04 (ranges 0.23 to 0.25, 0.66 to 0.68, 0.98 to 1.10; reading error about 0.03).
- Table II of 2611.07864: M_pi* = 213(13), 228(13) MeV; d kappa / d M_pi = -0.56(10), -0.24(19); physical pion mass used 138 MeV; ensembles at 200 and 280 MeV share one lattice spacing; discretisation named the principal outstanding systematic.

## 3. Gates (registered before computing)

- **H-G1.** The boundary of the model (item 2) agrees with the figure readings above to within 30% at x = 0, 1, 2.
- **H-G2.** The deuteron axis is drawn only with a source threshold with a stated uncertainty (met by 2611.07864) and is labelled with its limits (one lattice spacing, no electromagnetism, two EFT schemes that differ by 15 MeV).
- **H-G3.** The model's margin at the physical point (Delta - 0.511 = 1.01 MeV) is within 30% of the margin from measured masses (0.7823 MeV). Known before the run to be marginal (29%); the gate is recorded as the same 30% used for H-G1, not tuned.
- **H-G4.** The physical point (x = y = w = z = 1) lies inside the region where hydrogen and deuteron both exist.

If H-G1 or H-G4 fails, the map is not read. If H-G3 fails, thresholds are quoted only as ratios to the physical values.

## 4. Output

A table over x in 0 to 3 and y in -0.4 to 2 at w = 1, with the three regimes (proton decays; hydrogen unstable, capture allowed; hydrogen stable); the boundary y_b(x) with an uncertainty from the errors of Table 1 (normal, independent: an assumption); the boundary along w; the threshold z* with propagated error; and the combined region "hydrogen and deuteron both exist" under the **stated assumption that the two conditions are independent** (not tested: no source computes them together).

## 5. Reading rule

The map is a bookkeeping of two published conditions, not a new calculation of nuclear physics. A region is called "allowed" only inside the stated assumptions. The result is not read as a statement about universes beyond the family of parameters on the axes. Nothing enters `findings/`.

## 6. Limits written now

The mean quark mass is held fixed for the stability condition and the quark mass difference is held fixed for the deuteron condition; their joint dependence is unknown. Borsányi's splitting is linear in y and x as a model; the figure shows it is. The deuteron condition rests on an EFT extrapolation from two lattice pion masses at one lattice spacing, and an earlier chiral-EFT study with one ansatz (Baru et al.) predicts the opposite trend below the physical mass (unbinding near 50 MeV); the two are not reconciled here. The QCD scale is held fixed, so the map is in units of Lambda_QCD, not in units of the Higgs scale.
