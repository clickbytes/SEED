# Where the project stands (updated after iteration 29, 2026-12-06)

One page. Details: `verdicts.md`, `negatives.md`, `iterations/`, `experiments/probes.md`.

## What exists
- An instrument set (`src/seed`): dimension and Buckingham-Pi tools, a 166-equation corpus with a frozen train/held-out split, determinacy and analogy analyses, a numerology meter with chance nulls, a one-variable law search (`fit`), a parameter ledger, and small atom/nucleus/molecule operators (`atlas.shells`). 98 tests.
- A probe log (`experiments/probes.md`, 76 rows) and a negatives table.

## What the evidence says so far
1. **One seed behind all laws (H4): not supported.** 61% of physics laws are fixed up to one number by units alone; shared forms map onto known principles, and the count of cross-domain classes (25) is the same when domain labels are shuffled (iteration 24), so it carries no evidence of cross-domain unity; chemistry/biology/economics fix far less by units (19% in a small sample).
2. **Instrument limits are known, and one improved.** Description-length ranking (`fit.search(mode="mdl")`) lifts strict recall of planted laws from 74% to 92% at noise 1e-3 and removes most longer-shape overfits, but only for short laws: for 5-leaf planted laws it is worse than maximum error at noise >= 1e-2 (iteration 18). Opt-in, report both. Adequate for precise one-variable data (tie-aware recall 100% at noise <= 1e-3); at noise >= 1e-2 it names a family, not a law; blind multi-number relations at the 0.5% level are invisible.
3. **Filling operators work where the level order is given.** Atoms: 35/36 ground-state multiplicities; diatomics 8/8 (one external input); the level order is a one-parameter family n + alpha*l (window (2/3, 1)); ionisation-energy drops predicted with 74-86% accuracy against 52-59% by chance for Z <= 54; beyond Z = 54 the pooled accuracy is 72% against a chance 95th percentile of 70% (marginal), and every registered gate outside the fitting region (iterations 5-8, 23) was missed by 1-11 points.
4. **Nuclear magic numbers are not reproduced** without supplying the answer, in three model families (best: six of seven, 28 missing).
5. **Magnitudes are not predicted** by a Slater-rule model (rank correlation 0.69-0.85).
6. **Numerology on CODATA ratios: negative.** With integer- and fraction-matched nulls and a 3-sigma rule, no formula of up to 4 leaves from {1..9, pi, e} matches any dimensionless nucleon/lepton ratio or pairwise product within its uncertainty; planted 4-leaf formulas are found 95% of the time at precision <= 1e-8. The Koide relation (Q = 2/3 within 0.9 sigma) is the one survivor; its chance probability within a six-member family is about 0.2-0.6%.
7. **Free-shift laws and Moseley.** Kepler and Balmer are recovered exactly (exponent 1.50 at 1.2 x rounding noise; held-out Neptune 0.06%). For Moseley's law the data prefer (Z - 0.36)^2.065 over the textbook (Z - 1)^2 (310 x rounding noise for the textbook pair against 39 x for the best), replicated with xraydb-tabulated energies (iteration 30) after a first pass on recalled values; neither pair is a derived constant. The exponent 2.065 holds for Z = 12..30 only: in four Z windows up to Z = 80 it drifts to 2.225 (iteration 31).
8. **The numbers left in laws** (once units fix the rest): 55% are 1, 21% small rationals, 19% contain pi, mostly from geometry (15 of 19), not from the SI constants.
9. **Analogy engine controls (iterations 24, 26, 27).** The count of cross-domain classes is unchanged when domain labels are shuffled; with domains balanced the classes are *more* domain-specific than chance (96% of 200 subsamples). No support for form sharing across domains.

## What this is not
No new law, no numerology claim, no evidence for a universal structure. Twenty-nine iterations produced three retractions or errata (the near-integer meter criterion, the Moseley degeneracy claim, the cross-domain count) found by the project's own controls. The supported content is: a toolkit, honest limits, and a set of well-recorded negatives. Whether to continue is the owner's decision (`verdicts.md`).
