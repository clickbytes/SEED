# Iteration 123 report (2026-12-07): scale sensitivity table

Plan: [`iter-123.md`](iter-123.md), committed before any exponent was computed (commit 7d01856), with revision 1 (section 8) committed before the run (commit 8f498eb). Script and output: `experiments/2026-12-07-iter123/scale123.py`, `output-scale123.txt`. Probe 156. Analytic bookkeeping: no statistics, no finding.

## Revision 2 (after a second external review, after the results; these numbers replace the ones below where they differ)

Output: `output-scale123-rev2.txt` (the first run stays in `output-scale123.txt`). Changes, all after the results were seen and so not covered by the registration:

1. **Proton mass scaling.** The sigma-term factors divided the quark masses by our-world values, so doubling v with every dimensionless input fixed raised m_p by 2^1.08 and lowered m_e/m_p by 5%. They now use (m_u + m_d)/Lambda_3 and m_s/Lambda_3: the exponent of m_p in v/M_Pl is exactly 1 and m_e/m_p no longer depends on v/M_Pl. Proton mass exponent in alpha_s: 5.44 (was 5.92).
2. **Neutron decay phase space.** The rate was proportional to Delta^5, which stays positive as Delta falls to m_e. It now carries the phase-space integral f(q), q = Delta/m_e (no Coulomb or recoil corrections), which vanishes at q = 1. At the model's reference (q = 2.98) d ln Gamma / d ln Delta = 6.09 and d ln Gamma / d ln m_e = -1.09 at fixed Delta (at the measured q = 2.53: 6.54 and -1.54). The electron Yukawa now matters for the decay rate, which depends on **11 inputs** (B1 maximum, was 9).
3. **Margin table.** Two conventions, each labelled with its own verdict: A (only the electromagnetic term follows alpha, m_p fixed) loses hydrogen at alpha x 2.01; B (m_p also follows alpha through M_Z at fixed alpha_s(M_Z)) at **alpha x 1.65** (was 1.63). At alpha x 2.0 they disagree in sign (+0.009 and -0.615 MeV): the answer depends on what is held fixed. The model's margin at the reference is 1.009 MeV against 0.7823 MeV from measured masses, 29% too large; the "1.64 to 1.78" of iteration 114 came from yet another procedure (the split forced to the measured difference). The published two-parameter boundary (Borsányi et al., Science 347, 1452, 2015, figure 3) is the reference to compare with and was not read.
4. **Controls.** C1 now includes the tau formula (8 of 8). C2 compares two definitions (both exact for an infinitely heavy nucleus; the measured ionisation energy of hydrogen is about 13.598 eV), so it checks the code and says nothing about how well the formulas describe the atom.

Unchanged: B1 and B3 not met (B1 maximum now 11; 14 silent inputs); rank 14, so 18 directions are felt by no observable of the list **to first order around the reference point**. Neither result means that 18 constants could be changed by finite amounts without consequence for matter.

## Controls

All five met: dimension check of the formulas that can be written with c, hbar, G (C1); hydrogen binding and Bohr radius against CODATA to 1e-11 and 1e-9 (C2); proton mass exponent in alpha_s 5.92 and at most 0.074 in every quark Yukawa coupling (C3); neutron minus proton: +3.06 in y_d, -1.44 in y_u, -0.94 in alpha (C4); thresholds of iteration 114 reproduced, alpha x 2.009 and quark splitting x 0.600 (C5; this checks the code and the shared coefficients, not the physics).

## The table in words (22 observables, 32 inputs, threshold |exponent| > 0.1)

| observables | inputs that matter | largest exponents |
|---|---|---|
| hydrogen binding, Bohr radius, fine structure (1 to 3) | alpha, y_e, v/M_Pl | 2, 1, 1 for the binding energy; 4 for alpha in the fine structure |
| hyperfine, molecular vibration and rotation (4 to 6), m_e/m_p (20) | the same, plus alpha_s and sin^2 theta_W through the proton mass | alpha_s: -5.9 (hyperfine, rotation, m_e/m_p) |
| proton mass (8), pion mass (9) | alpha_s (+5.9), v/M_Pl (+1.1), sin^2 theta_W (-0.3, see limits); for the pion also y_u (0.16) and y_d (0.34) | quark masses: at most 0.07 for the proton |
| neutron minus proton (10) | alpha_s (-3.9), y_d (+3.1), y_u (-1.4), alpha (-0.9), v/M_Pl (+0.95) | the difference is a cancellation, so every exponent is large |
| neutron decay rate (12), helium fraction (13), Chandrasekhar mass (14) | the nucleon inputs above; the decay rate also y_c, y_b (0.24) and CKM s12 (0.107, borderline) | alpha_s: -19.5 for the decay rate (fifth power of the difference) |
| vacuum energy in proton units (17) | alpha_s (-23.7, fourth power of m_p), v/M_Pl (-4.3), rho_Lambda (+1), and six more | |
| Higgs, W, dark-to-baryon ratio, fluctuation amplitude, muon and tau rates (15, 16, 18, 19, 21, 22) | each its own two or three inputs | |

Silent for the whole list at 0.1: y_t, CKM s23, s13 and delta, theta_QCD, the lightest neutrino mass, both neutrino mass differences, all four PMNS numbers, tau and n_s: **14 inputs**. The other 18 matter for at least one observable.

## Gates

| gate | result |
|---|---|
| B1: no observable depends on more than 8 inputs | **not met**: the neutron decay rate and the vacuum energy in proton units depend on 9 each (both are high powers of quantities that depend on several inputs: the fifth power of the neutron-proton difference, the fourth power of the proton mass) |
| B3: at least 18 inputs silent | **not met**: 14 at threshold 0.1; 14 at 0.03; 18 at 0.3 (sensitivity of the reading, not gated) |

**Rank**, which does not depend on the choice of inputs: the 22 by 32 matrix has rank 14 (effective rank 15 after setting entries of 0.1 or less to zero), so 18 directions of the 32-dimensional input space are felt by no observable of this list.

## Stability, kept apart from sensitivity (margin table)

The margin m_n - m_p - m_e of hydrogen with the linear split of iteration 114 is +1.009 MeV at the real values (measured masses give 0.78 MeV: the split overstates it by 0.23 MeV). Along alpha (m_p fixed as in iteration 114) it falls to zero at **alpha x 2.01**; if m_p follows M_Z at fixed alpha_s(M_Z) the threshold is **x 1.63**. So the "1.6 to 2" of iteration 114 is the spread between two ways of holding the other parameters fixed, not an interval. Along the quark-mass difference the margin vanishes at **x 0.60**, with the electromagnetic part fixed. Signs on both sides are in the output. The press comment attributed to the lattice authors (hydrogen collapses at roughly twice alpha) agrees with the first number only; the published boundary was not retrieved.

## Reading, with the rule written before the run

B1 and B3 are both **not met** for this list. The picture of iteration 118 (most inputs decouple from what we see) holds in part and is weaker than stated: 14 of 32 inputs are silent (18 directions by rank), and a few chains of powers (neutron decay, vacuum energy per proton mass) pick up nine inputs each. What comes out clearly is the structure: atoms and chemistry depend on three numbers (alpha, y_e, v/M_Pl); the nucleon scale adds alpha_s with a large exponent (the proton mass changes by 6% for 1% of alpha_s) and nearly nothing from the quark masses; the neutron-proton difference is a cancellation and so is sensitive to the light quark masses and alpha with exponents of order 1 to 4. This is a statement about this list of observables, a choice, and says nothing about physics beyond it. No entry in `findings/`.

## Limits

The list of observables decides the silent set (no flavour-changing, no neutrino, few cosmological observables). The exponents depend on the parametrisation: inputs are defined at M_Z, so sin^2 theta_W enters the proton mass only through M_Z in the one-loop transmutation (an artefact of the basis; a basis with alpha_s at the Planck scale would remove it and change the exponents of alpha_s); the rank does not depend on the basis. Coefficients (sigma-term fractions 0.05 and 0.03, the linear split, g_A fixed, the crude freeze-out temperature) are from memory; the neutron-proton cancellation amplifies errors in them. The running is one loop. Exponents are local; across a threshold only the margin table says anything. The point-nucleus limit 1/alpha is a different thing from the electron threshold for finite nuclei (near Z = 170 to 173 in the literature, not computed here).
