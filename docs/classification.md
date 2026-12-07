# Classification of the inputs and of the symbols (2026-12-07, owner's question after iteration 133)

**Status: a proposed rule, written before it is used.** The owner asked whether the project mixes quantities that do not belong together, and how they should be classified so that tests are conclusive more often. A test is inconclusive for two reasons: too little power, or a result with more than one explanation. The second depends on the classification. Rule: **each axis of the classification removes one named alternative explanation; it is the coarsest one that does; and it is fixed before the data are looked at.** Statements marked [memory] are not checked at a source here.

## Alternative explanations that recur in this project

| | explanation | example in this repository |
|---|---|---|
| A | unit convention | pi with epsilon_0 (4 pi in SI, none in Gaussian units) and with h (h = 2 pi hbar): iterations 82, 84, 113 |
| B | scale and scheme | Koide's relation holds to about 1e-5 for pole masses and only to about 0.2% for running couplings at M_Z (an outside text pasted by the owner; numbers not checked at their source) |
| C | choice of basis | "28 inputs" is a count in one electroweak basis |
| D | double counting | the proton mass follows from alpha_s; it is not a separate input |
| E | selection by the author of a corpus | the two limit links of iteration 133 stand side by side in one list |
| F | multiple testing | 169 probes at iteration 130, 176 now; Bonferroni over the log 0.0003 at iteration 130 |

## The 28 inputs by invariance

| class | what it is | inputs | can relations among them be conclusive? |
|---|---|---|---|
| I, observables free of convention | ratios of pole masses, moduli of mixing elements, alpha(0), M_W/M_Z | alpha; sin^2 theta_W on shell (= 1 - M_W^2/M_Z^2 [memory]); m_mu/m_e; m_tau/m_mu; m_H/v; three CKM moduli and the Jarlskog invariant; three PMNS angles; the ratio of the two neutrino mass splittings | yes; nearly all of the 263 bits are here (alpha and the lepton ratios) |
| II, depend on scale or scheme | running parameters | alpha_s; the six quark masses (each at a different scale in `src/seed/ledger.py`) | only within one sector at a common scale; within QCD the ratios of quark masses at one scale hardly run [memory]; quark-to-lepton ratios and ratios across scales are not numbers of nature |
| III, not measured | only bounds | absolute neutrino mass; delta_PMNS (weakly); theta_QCD | no: nothing to fit |
| IV, environment or initial condition | may not be a parameter of a law | the cosmological term | a separate question |
| V, dimensioned | set the unit | one mass scale; G | only as ratios; one number is a convention |

**Rule for numerical searches from now on:** class I only; class II only within one sector at one stated scale and scheme; classes III and IV never mixed with I.

## Symbols in formulas

Five categories, assigned mechanically (from the dimension vector and the list of SI defining constants), never by judgement: (1) variables of the law; (2) dimensioned constants of nature (G, h, hbar); (3) SI defining constants (c, k_B, e), fixed by definition; (4) artefacts of the unit system (epsilon_0, mu_0, Z_0); (5) material or model parameters and pure numbers. **Rule for nulls:** relabelling and shuffling only within a category. The null of iteration 133 (T3) did not do this; the corpora of Constantin et al. give only per-formula counts of variables, numbers and constants, not which symbol is which, so it could not be done there mechanically.

## What the rule would have changed

- The association of pi with epsilon, G and h (F008) mixes categories 2 and 4; iteration 113 had already split it and found that pi travels with h and epsilon, i.e. with conventions (explanation A). Nothing to rerun.
- The flavour searches of iteration 119 mixed classes I and II; their negative result stands, but a positive result there could not have been read.
- Koide's relation should be stated with its class: pole masses (class I for leptons).
