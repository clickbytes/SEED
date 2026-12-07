# Owner checkpoint (2026-12-07, updated after iteration 156)

For the project owner, in plain terms. Detail: [summary.md](summary.md), [timeline.md](timeline.md), [negatives.md](negatives.md), [findings](../findings/README.md). The older version of this page is in the git history (last refreshed after iteration 63).

## What is true now
- The original hypothesis (one hidden seed behind all laws) is **not supported**. What the measurements show is that formulas share structure that is all known physics: shared textbook pieces (F005), exact limits between theories (F006), simple symmetries (F007), and a pi that is a sphere, a cycle or a Gaussian, and so a fingerprint of three-dimensional space (F008, iteration 105).
- Three leads that looked like more were withdrawn or shrank when tested against something independent: "units fix most laws" (F001, withdrawn), the cross-domain forms (F004), the numerology on CODATA ratios (F003, negative, now extended to 5 and 6 leaves by a GPU search).
- Constants: many follow from a few (eight atomic constants are alpha, the electron mass and conventions); the three forces do not meet in the Standard Model (77 sigma); 28 independent inputs remain in the particle-physics and gravity catalogue (33 with the cosmological inputs); where relations fail to close, so far the cause is on the measurement side. See [constants-map.md](constants-map.md).
- What was **not** confirmed outside the project's own sources: F006 and F007 on equations parsed from Wikipedia; on the QUDT definitions (iteration 122) F005 transferred (mostly one ratio shape), F006 did not reproduce (0 links, 5.1 expected), F007 could not be decided (tests under their power threshold) and F008 had no source.

## Added after iteration 134 (in plain terms)
- **The Higgs sits unusually close to the edge of stability** (iteration 134, figure in the README): about one random parameter point in a thousand is as close. If that is a law, the Higgs mass follows from the top mass and the top pole mass is about 170.8 GeV; a future electron-positron collider can decide.
- **Held for you:** the spectral-seed test (iteration 131 plan, lead 42) and the rerun of the F005 nulls with 5,000 draws were both stopped by you and are not run; say "run" for either.
- **A classification of the constants** by what conventions change ([classification.md](classification.md)) is written down as a rule for future tests.

## After iteration 155 (in plain terms)
- No seed has been found. The best combined candidate (λ = 0 at the Planck scale, the Higgs as the inflaton, one modulus τ for the neutrinos) does not pay in bits for its choices (iteration 155). Only predictions sealed now can change that: the top mass, r, and the neutrino phase δ.
- The whole state is in [review-156.md](review-156.md); the plan is the tree in [plan-graph.md](plan-graph.md); how the work runs is in [framework-core.md](framework-core.md).
- **Waiting for you:** lead 42 ("run"), the form of SEED-10, the iteration 139 rerun ("run"), the name, visibility, and the QUDT report.

## After iteration 156 (in plain terms)
- **The computer is now used in full.** The graphics card (RTX 3070 Ti) runs the Standard Model couplings up to the Planck scale for millions of parameter sets per second, against about 40 per second before. Its results equal the old code to 15 digits. The fast modes serve only to search; anything written into the records is recomputed at full precision ([compute.md](compute.md)).
- **S1 closed negative (iteration 156).** No published work ties the strength of gravitational waves from inflation (r) to the top mass alone, because r depends on a further free number, ξ. So the predictions we have sealed can earn at most +9.6 bits, below the bar of 10.
- **Next for the session:** S3 (compare the neutrino phase with NuFIT 6.0), then S2 (census of symmetric points, run on the graphics card). **Waiting for you:** unchanged (lead 42, SEED-10, iteration 139, name, visibility, QUDT).

## Decisions waiting for you
1. **A second independent source: used (iteration 122).** The QUDT units vocabulary (public, CC BY 4.0) needed no decision from you; the replication result is above. Four QUDT definitions are wrong in their own text; reporting them to its maintainers is your call. Two further sources need you: Wolfram `FormulaData` (a free developer licence or cloud account, in your name) and the OpenStax key equations (the publisher forbids use by AI systems without permission, so it would have to be asked). Neither is required to proceed. The pi census (F008) has no replication source and stays scoped to one source.
2. **The next plan**: the retrospective (109-111) is done (two rules, one open question) and the synthesis note ([synthesis.md](synthesis.md), section 8) lists six candidate tests: pi in compact against non-compact formulas (cheapest), operator dimension of the 28 inputs, the flavour sector, a second source, scale sensitivity, a common-cause check. Pick one or more. Done since: candidate 1 (H-conic, iteration 117) and 6 (common cause, iteration 116); iteration 115 tested the discrete inputs (colours not forced). Also done: 2 (operator dimension, iteration 118: the two relevant parameters are the most extreme numbers) and 3 (flavour, iteration 119: only the lepton Koide relation survives a look-elsewhere). Candidate 4 (second source) is answered by iteration 121; 5 (scale sensitivity table) is open. **The full grading of every direction and the proposed order (iterations 122 to 125: replication on QUDT, scale sensitivity, how special the Standard Model's content is, one report) is in [analysis-120.md](analysis-120.md), sections 5 and 7.** The plan written out as a tree of branches and leaves is [plan-tree.md](plan-tree.md). Say if you want a different order; otherwise that order is followed.
3. **Name.** ATLAS collides with CERN's experiment; rename before any public release.
4. **Visibility.** The repository is on GitHub; check its visibility setting before sharing.

## Housekeeping
Tags v0.1 to v0.26 (later work under "Unreleased" in the changelog); 195 probe rows; 117 tests; `python scripts/audit_docs.py` must be clean before every merge. The goal-hook feedback of earlier sessions about "external data" is resolved by decision 1: until a source exists the branch stays recorded as partly tested.
