# Iteration 106 report (2026-12-06)

Plan: [`iter-106.md`](iter-106.md). Output: `experiments/2026-12-06-iter106/output-iter106.txt`. Probe 141.

## E. How many numbers are independent?

| | count |
|---|---|
| inputs of established physics (Standard Model with Dirac neutrinos 26, plus G and the cosmological constant) | **28** |
| pure numbers, after one mass (for example the Planck mass) is taken as the unit | **27** |
| fixed by the SI definition (c, h, e, k_B): conventions, not physics | 4 |
| derived constants in the ledger | 27 (12 by checkable relations, 6 by definition, 9 renamings such as Yukawa couplings) |
| inputs if the three proposed relations all held | 25 |

The three proposed relations, with the numbers of iterations 103-106:

| would become derived | from | status | theory |
|---|---|---|---|
| m_tau | m_e, m_mu (Koide) | closes, 0.9 sigma | none |
| theta_12 (Cabibbo angle) | m_d, m_s: sin theta_12 = sqrt(m_d/m_s) | closes, -0.9%, 0.2 sigma with orientation quark masses (5% uncertainty) | textbook mass-matrix textures; not a consequence of the SM |
| alpha_s | alpha, sin^2 theta_W (unification) | does not close in the SM (77 sigma); closes only with supersymmetric partners at 1-3 TeV, not observed | grand unification |

So in established physics **no input reduces to others**: everything that is derived is either a definition, a renaming, or a relation among derived quantities. Two numerical relations close without being explained, and one would close only with particles not seen.

## G. Where dependencies do not close

From the calculations of iterations 103-104:

| place | size | side | what would settle it |
|---|---|---|---|
| alpha from Rb recoil vs Cs recoil | 5.5 sigma | measurement | a third independent recoil experiment or a found systematic error |
| alpha from the electron magnetic moment vs Cs | 3.9 sigma | measurement (or QED at five loops) | as above |
| M_W from CDF II vs the SM | 4.5 sigma (other experiments agree with the SM at 0.9 sigma) | measurement | new W-mass measurements (LHC) |
| muon anomaly vs SM | 3.2 sigma with the data-driven hadronic term (PDG 2024); agreement with the 2025 lattice term | hadronic theory | reconciling e+e- data with lattice QCD |
| the three gauge couplings at high energy | do not meet in the SM (Delta -4.9 in alpha^-1) | theory | new particles between M_Z and 10^16 GeV, or no unification |
| Koide relation | closes to 1e-5 with no reason | theory (unexplained agreement) | a theory of lepton masses, or a tau-mass measurement that moves away from 1776.97 MeV |

Known open problems of the same kind that were **not computed here** (general knowledge, values not rechecked in this iteration): the neutrino masses (the SM without extra inputs predicts zero; oscillations show they are not), the Hubble constant (local distance ladder vs the cosmic microwave background, about 5 sigma), the neutron lifetime (beam vs bottle experiments, about 4 sigma), the strong CP angle (bound below 1e-10 with no reason for it to be small), and the size of the cosmological constant (about 1e-122 in Planck units).

## Reading

The owner's guess was that constants might follow from one another, and that where they do not close something unknown is hiding. The map supports half of it: many constants do follow from a few (eight atomic constants are alpha, the electron mass and the SI conventions; alpha at 91 GeV follows from alpha at rest; the proton mass mostly from the strong coupling). But the 27 pure numbers at the bottom do not follow from each other in any established theory. The non-closures we can compute are today all of the measurement kind or the hypothesis kind (unification). The one unexplained regularity is Koide's.
