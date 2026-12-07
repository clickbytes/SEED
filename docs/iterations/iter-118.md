# Iteration 118 plan (2026-12-07): are the mysterious numbers the relevant ones? Operator dimension of the free inputs

Graph node D of the owner's step graph and candidate test 2 of the synthesis. Hypothesis (synthesis, section 5): the numbers that look most mysterious (extreme smallness) are the ones with positive mass dimension (relevant parameters, additively sensitive to every scale) and the periodic ones, because the rest wash out at low energy.

## Classification (fixed before the ranking is computed)

The 33 free continuous inputs of iteration 116, each given a class and a **smallness measure** s = |log10 x| in decades, where x is the value of the parameter in its natural unit:
- **relevant** (positive mass dimension): the Higgs mass parameter mu^2 (x = (m_H / M_Planck)^2, dimension 2) and the cosmological term (x = rho_Lambda / M_Planck^4, dimension 4);
- **marginal** (dimensionless): the three gauge couplings (x = value), the nine charged-fermion Yukawa couplings (x = sqrt 2 m / v), the four CKM and the four PMNS numbers (x = sin of each angle; phases x = phase / pi), the Higgs quartic (x = m_H^2 / (2 v^2)), theta_QCD (x = the neutron-dipole bound 1e-10, so s is a lower bound);
- **irrelevant** (negative dimension): Newton's constant, represented by (m_p / M_Planck)^2, which is analysed separately in part C and is **excluded from the ranking** (the ranking is repeated with it); the three neutrino masses (x = m / v with m = 0.05 eV as a placeholder; marginal if Dirac, irrelevant if Majorana, so reported in both readings);
- **initial-condition numbers** of cosmology: Omega_b h^2, Omega_c h^2, tau, A_s, n_s (x = value; A_s = 2.1e-9), kept as their own class.
Values not in the repository's sources (CKM, PMNS, A_s, tau, n_s, the neutrino mass, the neutron-dipole bound) are from memory and flagged.

## Gate

**Gate D:** the two relevant parameters occupy the top two places of the smallness ranking. One-sided permutation test: probability that two items drawn at random from the 33 (32 without G) occupy ranks whose sum is at most the observed sum. Reported with and without the neutrino masses, with and without G. The hypothesis is called supported only if the two relevant numbers are the top two in the main ranking (without G) and the exact p is below 0.01 (it is at least 1 / C(32,2) = 0.002 when they are first and second).

## Part C analytic: can a marginal coupling make a 19-decade hierarchy without tuning?

One-loop running of the strong coupling from alpha_s(M_Z) = 0.118: b0 = 23/3 (5 flavours) below m_t = 172.7 GeV and 7 (6 flavours) above. Compute (i) the one-loop Lambda_QCD (where the coupling diverges), (ii) alpha_s^-1 at the Planck mass, (iii) the exponent needed: ln(M_Planck / Lambda_QCD) = 2 pi / (b0 alpha_s(M_Planck)). The registered question: is the 38-decade smallness of (m_p / M_Planck)^2 produced by a number of order 10 to 100 (alpha_s^-1 at the Planck scale), i.e. without additive fine-tuning? The comparison: the cosmological term and mu^2 receive additive contributions at every scale (memory), the QCD scale does not.

## Limits written now

Smallness in decades is not tuning: it is the same word for a number whose smallness is natural and one whose smallness needs cancellation, which is the distinction part C addresses; the measure compares a parameter with its natural unit chosen by me; the memory values are approximate and no value matters beyond its decade; classes of the neutrino masses depend on the unknown Dirac or Majorana nature.
