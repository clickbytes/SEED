# Iteration 127 plan: the seed as a one-parameter slice (written before the slices are computed)

Reason: the owner asked whether the seed, which looks very complicated, could be one number or a function, and gave a parametrisation of a line in the space of four dimensionless inputs: alpha(s) = alpha_0 e^{a s}, m_e/Lambda = (m_e/Lambda)_0 e^{b s}, (m_d - m_u)/Lambda = (...)_0 e^{c s}, (m_d + m_u)/(2 Lambda) = (...)_0 e^{d s}. An external note on hydrogen and deuterium (kept outside the repository, in Polish) was read as the direction: it supplies the measurement-anchored linear model of the splitting and the pointer to the deuteron threshold. Kind: bookkeeping of published conditions along chosen lines, not a finding. An exploratory run with four lines was made while answering the owner, before this plan was written; it is recorded here as exploratory and its numbers are not used as a result.

## 1. Question

Is there a physically motivated direction (a, b, c, d) along which the conditions for hydrogen and deuterium reduce to an interval of one number s? What is the interval for each fixed direction, and where does the observed universe (s = 0) sit in it?

## 2. Facts that bound the question (stated now)

- Only dimensionless ratios matter, so s is defined up to its sign and scale, and varying the QCD scale Lambda at fixed Higgs vev and alpha is the same line as direction D1 below with s replaced by -s. It is not a separate direction.
- Iteration 123 found rank 14 for 22 observables against 32 inputs. A single number therefore describes a slice, not the seed: which direction is a choice of the analyst, not a result.

## 3. Models (both registered, neither tuned)

Units of Lambda. Neutron minus proton Delta/Lambda = Q e^{c s} + E e^{a s} with the QCD part following the quark-mass difference and the electromagnetic part following alpha.

- **M1 (Borsanyi et al., Table 1, central):** Q = +2.52, E = -1.00 MeV (at the real Lambda). Overstates the physical-point margin by 29% (iteration 125).
- **M2 (anchored to the measured splitting 1.2933 MeV with the published ratio QCD/QED = -2.49):** Q = r D/(r - 1), E = -D/(r - 1), r = 2.49, D = 1.2933 MeV (about +2.161 and -0.868). Reproduces the measured splitting by construction.
- m_e = 0.5110 MeV times e^{b s}. Hydrogen is stable against electron capture iff Delta > m_e; the free proton is stable iff Delta > -m_e.
- **Deuteron:** bound iff z = (M_pi/138)^2 = e^{d s} < z*, with z* = 2.38 (Weinberg, 213 MeV) or 2.73 (KSW, 228 MeV) from Table II of arXiv 2611.07864. If d = 0 the deuteron condition is reported as "not informative along this line" (the source has no electromagnetism or isospin breaking), not as satisfied.
- Errors: Q and E drawn as independent normals with the errors of iteration 125 (0.29 and 0.16 MeV); this independence is an assumption.

## 4. Directions registered now (a, b, c, d)

- D1 Higgs vev, all fermion masses together, alpha and Lambda fixed: (0, 1, 1, 1).
- D2 alpha only: (1, 0, 0, 0).
- D3 light-quark masses only, m_e fixed: (0, 0, 1, 1).
- D4 electron mass only: (0, 1, 0, 0).
- D5 quark-mass difference only, mean quark mass and m_e fixed: (0, 0, 1, 0).
- Not included: alpha coupled to Lambda through unification (needs a unification model and a coefficient not read from a source); this is a listed open direction, not a result.

## 5. Gates (registered before computing)

- **L-G1.** The two single-axis thresholds of iteration 125 are reproduced: along D2 the hydrogen limit is alpha x 2.01 (M1) to within 0.01 and x 1.90 (M2) to within 0.01.
- **L-G2.** Along D1 (the only direction where all three masses move together) the physical point s = 0 lies inside the interval where hydrogen is stable and the deuteron bound, for M1 and for M2.
- **L-G3.** For every direction the code prints the interval for hydrogen alone, for the proton alone, for the deuteron alone, and combined, with the 16th and 84th percentile of each edge from the draws.

If L-G1 fails the code is wrong and nothing is read. If L-G2 fails the statement "the observed universe sits inside a one-parameter window along the Higgs line" is dropped and the failure recorded.

## 6. Reading rule

An interval of s is a statement about two published conditions along a chosen line. It is **not** a probability and is not read as a degree of fine-tuning: there is no prior on s (the erratum on 1e-123 applies). Nothing enters `findings/`. The deuteron condition along any line rests on one source at one lattice spacing, without electromagnetism, and conflicts with an earlier one-ansatz source (unbinding near 50 MeV). The intervals for the proton and hydrogen use a linear model of the splitting.
