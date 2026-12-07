# SEED: report on the whole project (after iteration 126, 2026-12-07; brought up to iteration 138, tag v0.26)

> Iterations 139 to 155 (branch Λ, the seed families, the envelope, inflation, the bit budget) are gathered in [`review-156.md`](review-156.md); the live plan is [`plan-graph.md`](plan-graph.md).

One document for a reader who has not followed the 126 iterations. Everything below points to a record in this repository; nothing here is a new result. Scope and caveats are repeated where they matter. Where a statement was corrected, the correction is named.

## 1. Three questions

The project asked one question, whether the laws of physics share a hidden mathematical structure, and found it separates into three:

1. **Formulas:** do textbook formulas share pieces, symmetries and limits beyond what textbooks already say?
2. **Numbers:** do the dimensionless constants (about 28 in the particle-physics and gravity catalogue, 33 with the cosmological inputs) obey a short formula, or which of them matter for which phenomena?
3. **Framework:** which properties of matter follow from the rules of the theory, and which from the values of its parameters?

## 2. What the evidence says, by question

### Formulas (findings in [`../findings/`](../findings/README.md))

| result | strength and scope |
|---|---|
| F005 laws are built from shared pieces: 11 pieces save 9.3% (826 bits) of 100 Feynman formulas (null 4 bits) | holds in two sources, but on the QUDT definitions 292 of the 322 saved nodes are one ratio shape (iteration 122); known principles (Lorentz factor, Boltzmann factor, inverse square) |
| F006 theories are linked by exact limits: 4 links, 3 relations in 120 formulas, finder recall 20 of 21 | **not replicated** on QUDT (0 links, 5.1 expected, power 0.96); replicated weakly on the Wikipedia list of Constantin et al. (iteration 133: 2 links against a null maximum of 1, both a law and its generalisation); p = 0.0010 on the first source with 1,000 relabellings (iteration 130) |
| F007 exchange symmetry (23 of 57, null 9.9) and scaling beyond units (39 of 117, null 30.5) | holds with the authors' units; weak; **undecided** on QUDT (three tests under 0.80 power) |
| F008 pi in a formula is a sphere, a cycle or a Gaussian normalisation: 56% of nodes explained by rules written first | one source; no second source has pi nodes to test |
| F003 no formula of up to 4 leaves (up to 6 on GPU) matches a CODATA ratio within 3 sigma | negative with measured power; the Koide relation for leptons is the one survivor, known since 1981 |
| F004 shared forms are domain-specific | negative |
| F001 "units fix most laws" | **withdrawn**: 26% on an independent corpus against a vocabulary null of 47.6% |

Reading: structure exists, it can be measured with controls, and every piece found maps onto known physics. No unexplained common generator was found.

### Numbers

- Ledger of 33 free inputs; 28 independent in the particle-physics and gravity catalogue; the three gauge couplings do not meet without new particles (77 sigma); the cosmological term and the Higgs mass term are the two parameters with positive mass dimension and the smallest (123 and 34 decades): `experiments/2026-12-07-iter118/`.
- **Scale sensitivity (iterations 123, revised after a second external review):** of 22 observables, atoms depend on three numbers (alpha, the electron Yukawa, v over the Planck mass), the proton mass on alpha_s with exponent 5.4 and on the quark masses by at most 0.07, the neutron-proton difference is a cancellation (exponents 1 to 4); 14 of 32 inputs are silent and the rank of the matrix is 14; both registered gates (at most 8 inputs per observable, at least 18 silent) failed: `experiments/2026-12-07-iter123/`.
- Numerology on the numbers is closed: the inputs hold about 263 bits and each added leaf needs 43 times more precision.
- **Higgs near-criticality (iteration 134), the one relation between two inputs with a mechanism.** With three-loop running (reproducing Buttazzo et al. to 0.0001) the measured point gives lambda(M_Pl) = -0.0106 and beta_lambda(M_Pl) = +0.00017; 23 and 4 of 20,000 random (M_t, M_h) are as close under two registered priors (p = 0.0012, 0.00025). The condition lambda = beta = 0 at M_Pl would remove one input and needs a top pole mass of 170.8 GeV (watch list). Not blind; a lead (41), not a finding. Figure: [`figures/lambda-criticality.png`](figures/lambda-criticality.png).
- **Statistics of the whole project (iteration 130).** With nulls of 1,000 to 100,000 draws F006, F007 and F008 have p = 0.0010 to 0.0020; in a table of 21 gated tests 10 pass a Bonferroni correction over the table and 4 over all probes; the F005 rows are bounds set by 100-draw nulls (a rerun with at least 5,000 draws is open).

### Framework

- **Charges (derived, corrected).** Anomaly cancellation **together with the Higgs couplings** fixes the charges 2/3, -1/3, -1 for one generation and makes a proton-plus-electron system neutral for every odd number of colours. It does not fix the neutron's charge once a right-handed neutrino is allowed (a free B - L direction): in the standard assignment hydrogen 0 and deuterium 0, with a B - L admixture epsilon: 0 and epsilon. An external review found that the first statement ("anomalies force exact neutrality of atoms") was too broad and that the B - L family had not been derived with the Higgs couplings: erratum in [`iterations/iter-115-report.md`](iterations/iter-115-report.md), `experiments/2026-12-07-erratum115/`.
- **How special is the observed content (iteration 124, a recomputation of known work).** Counting anomaly-free chiral sets of SU(3) x SU(2) x U(1) multiplets with hypercharge in sixths up to 2 in size: 0 sets of 3 multiplets, 186 of 4, 4 of 5, 2282 of 6. The observed generation is the only set of 5 (up to exchanging 3 and 3bar) with a Higgs mass for every fermion, and nothing smaller has that: it is **minimal, not selected**; 151 sets of size 6 share the properties tested: `experiments/2026-12-07-iter124/`.
- **When hydrogen and deuterium exist (iteration 125, bookkeeping of two published conditions).** Hydrogen is lost at alpha x 2.0 (range 1.6 to 2.5) or when the quark-mass difference falls to 0.6 of its value (Borsányi et al. 2015); the deuteron is bound below about 2.4 to 2.7 times the real light-quark mass (Baeza-Ballesteros et al. 2026; one lattice spacing; no electromagnetism); the two conditions are combined only by assuming independence: `experiments/2026-12-07-iter125/`.
- **How many terms symmetry allows (iteration 132).** The Hilbert series of the Standard Model fields, reproduced exactly against the published counts (2, 84, 30, 993 at dimensions 5 to 8 for one generation; 12 and 3,045 for three), gives 13 renormalisable operators for one generation and 61 for three; the theta term of QCD is one of them and is absent, which makes lead 33's failure criterion exact.
- **Which equations of motion symmetry allows (iteration 135).** For a real scalar to order 2, rotations with Lorentz boosts leave the Klein-Gordon operator (the mass is the one free ratio); Galilean boosts of a real field leave no time derivative, and with the phase rule of mass m exactly the Schrodinger operator. Known physics, recomputed with two independent methods.
- **The global form of the group does not select the content (iteration 136, registered, gate not met).** The Z6 quotient picks the observed fermion skeleton only among sets of up to 6 multiplets without SU(2) triplets; with a seventh multiplet there are other skeletons, and with triplets one exists already at size 5, with exotic charges and a Higgs mass for every fermion. Lead 40 narrowed.
- **Textbook dynamical systems are not more symmetric than random ones (iteration 138).** In 36 ODEBench systems the counts with scaling, translation, sign-flip or time-reversal symmetry are within a null of 1,000 relabellings (no upper p below 0.18).
- Three colours are not forced by anomalies (every odd number up to 9 survives for one generation); the number of generations is not fixed by them; the 3-in-45 and 3-colour counts of [`analysis-120.md`](analysis-120.md) hold within the families checked.

## 3. The ladder of necessity

From mathematics to free inputs: (1) mathematics (pi is the same in every universe; its power n/2 measures the dimension of space); (2) symmetry and consistency (charges, which terms are allowed); (3) extremal principles and probability (conic shapes, maximum entropy); (4) scales set by couplings; (5) free inputs (about 28 numbers, about 33 with cosmology). The project moved some items down the ladder (charges: forced; colours: not forced) and found no item that moves from (5) upward by a short formula.

## 4. Negatives and corrections (records, not footnotes)

[`negatives.md`](negatives.md) keeps every failed gate and correction. The ones that changed what a reader should believe: F001 withdrawn (26% against a null of 47.6%); F006 not replicated on a second source; the decoupling picture of iteration 118 held only in part (gates of iteration 123 failed); two external reviews on 2026-12-07 corrected iterations 114, 115 and 123 (the Higgs couplings were part of the argument that fixes charges; the proton-mass formula did not scale with the QCD scale; the neutron decay lacked its phase space; a probability of 1e-123 was wrongly attributed to a log-uniform ensemble; the neutral-pion decay does not measure the number of colours when the charges follow the anomalies). The lessons, taken from the ledger of errors, are in [`lessons.md`](lessons.md): an error found by rereading the raw output of the same run is caught at once; the ones that lived long were ended by a null, an independent corpus or an outside source.

## 5. Where each claim lives (checked by `scripts/audit_docs.py`)

| claim | record | experiment |
|---|---|---|
| replication on QUDT: F005 passes narrowly, F006 not replicated, F007 undecided | [`iterations/iter-122-report.md`](iterations/iter-122-report.md) | `experiments/2026-12-07-iter122/` |
| scale sensitivity, thresholds as conventions | [`iterations/iter-123-report.md`](iterations/iter-123-report.md) | `experiments/2026-12-07-iter123/` |
| charge erratum (Higgs couplings, B - L family) | [`iterations/iter-115-report.md`](iterations/iter-115-report.md) | `experiments/2026-12-07-erratum115/` |
| anomaly-free sets, minimal not selected | [`iterations/iter-124-report.md`](iterations/iter-124-report.md) | `experiments/2026-12-07-iter124/` |
| conditions for hydrogen and deuterium | [`iterations/iter-125-report.md`](iterations/iter-125-report.md) | `experiments/2026-12-07-iter125/` |
| operator dimension of the inputs | [`iterations/iter-118-report.md`](iterations/iter-118-report.md) | `experiments/2026-12-07-iter118/` |
| directions and the ladder | [`analysis-120.md`](analysis-120.md) | `experiments/2026-12-07-analysis120/` |

## 6. Stopping rule and watch list

**Stopping rule (iteration 126).** No new numerical search on the inputs (no longer formula, no larger GPU, no flavour numerology, no cosmic coincidence) unless a trigger below fires; the work that remains is checking records, not producing results. Triggers, from the watch list in [`plan-tree.md`](plan-tree.md) and [`leads.md`](leads.md): a lattice or EFT calculation of the deuteron with electromagnetism and isospin breaking, or of the neutron-proton splitting at a different mean quark mass; a second, independent corpus of laws with per-symbol annotations; a measurement that moves a free input by more than five standard deviations.

**Waiting for the owner (none blocks anything):** access to Wolfram FormulaData in the owner's name; the publisher of OpenStax forbids ingestion into AI systems, so it is not used; a second analyst for blind gates; whether to report four wrong QUDT definitions to its maintainers; the name and visibility of the repository.

**Added after iteration 134:** a top pole mass of 170.8 GeV if lambda(M_Pl) = 0 exactly (iteration 134; sharpened in iteration 146 with the full matching to **170.97 ± 0.48 GeV**; decided by a threshold scan of top pairs at an electron-positron collider).

## 7. Limits of this report

A review written after iteration 127 ([`review-128.md`](review-128.md)) lists what this report and the project overlooked: prior art for the "other universes" branch, project-wide statistics, the Dirac assumption in the count of inputs, and the scope of the statement that every allowed term is present.

Everything rests on this repository's corpora and ledger. The formula results are about definitions and one textbook set with the authors' units; the numbers are about one catalogue of inputs; the framework results are counts inside a chosen space. Coefficients typed from memory are marked in the iteration reports. Prior art for the framework counts: three papers read (Batra et al.; Cebola et al.; Allanach et al.), all three in full; Geng and Marshak (1989) was read in full from a public preprint scan (iteration 129), and Minahan, Ramond and Warner (1990) from its abstract on OSTI. No claim here is stronger than its row in [`../findings/README.md`](../findings/README.md) or its iteration report.
