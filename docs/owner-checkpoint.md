# Owner checkpoint (2026-12-07, updated after iteration 120)

For the project owner, in plain terms. Detail: [summary.md](summary.md), [timeline.md](timeline.md), [negatives.md](negatives.md), [findings](../findings/README.md). The older version of this page is in the git history (last refreshed after iteration 63).

## What is true now
- The original hypothesis (one hidden seed behind all laws) is **not supported**. What the measurements show is that formulas share structure that is all known physics: shared textbook pieces (F005), exact limits between theories (F006), simple symmetries (F007), and a pi that is a sphere, a cycle or a Gaussian, and so a fingerprint of three-dimensional space (F008, iteration 105).
- Three leads that looked like more were withdrawn or shrank when tested against something independent: "units fix most laws" (F001, withdrawn), the cross-domain forms (F004), the numerology on CODATA ratios (F003, negative, now extended to 5 and 6 leaves by a GPU search).
- Constants: many follow from a few (eight atomic constants are alpha, the electron mass and conventions); the three forces do not meet in the Standard Model (77 sigma); 28 independent inputs remain; where relations fail to close, so far the cause is on the measurement side. See [constants-map.md](constants-map.md).
- What was **not** confirmed outside the project's own sources: F006 and F007 on equations parsed from Wikipedia; F005 to F008 have not been tested on any second independent set of formulas with units, because none was found (iterations 97 and 102).

## Decisions waiting for you
1. **A second independent source** of formulas with units, or of Lagrangians written by others. It is the one thing that would turn F005 to F008 from "holds in the textbook family" into a result about physics in general. If you know one (a textbook index, a paper's table), give it; otherwise those claims stay scoped to what they were tested on.
2. **The next plan**: the retrospective (109-111) is done (two rules, one open question) and the synthesis note ([synthesis.md](synthesis.md), section 8) lists six candidate tests: pi in compact against non-compact formulas (cheapest), operator dimension of the 28 inputs, the flavour sector, a second source, scale sensitivity, a common-cause check. Pick one or more. Done since: candidate 1 (H-conic, iteration 117) and 6 (common cause, iteration 116); iteration 115 tested the discrete inputs (colours not forced). Also done: 2 (operator dimension, iteration 118: the two relevant parameters are the most extreme numbers) and 3 (flavour, iteration 119: only the lepton Koide relation survives a look-elsewhere). Open: 4 (second source, searched in iterations 97, 102, 120 through GitHub, the Hugging Face index, the web and Wikidata, nothing meets the rule) and 5 (scale sensitivity table).
3. **Name.** ATLAS collides with CERN's experiment; rename before any public release.
4. **Visibility.** The repository is on GitHub; check its visibility setting before sharing.

## Housekeeping
Tags v0.1 to v0.23; 153 probe rows; 101 tests; `python scripts/audit_docs.py` must be clean before every merge. The goal-hook feedback of earlier sessions about "external data" is resolved by decision 1: until a source exists the branch stays recorded as partly tested.
