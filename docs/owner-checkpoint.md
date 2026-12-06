# Owner checkpoint (2026-12-06, refreshed after iteration 63)

For the project owner, in plain terms. Detail: `summary.md`, `verdicts.md`, `negatives.md`.

## What is true now
- The original hypothesis (one seed for all laws) is **not supported** by anything measured so far; the one thing the data say clearly is that units alone fix most of physics.
- The most useful products are tools with known limits: a chance-calibrated formula search (with recall curves), a dimensional-analysis toolkit, a corpus with a frozen split, and a probe log with a negatives table.
- Positive pieces that survived: filling operators for atoms and diatomics given a level order; Koide's lepton relation (within 0.9 sigma, chance about 0.2-0.6% within its family); Kepler and Balmer recovered from data with a held-out check.
- Things that did not survive or never worked: nuclear magic numbers without supplying the answer, ionisation-energy rules beyond Z = 54, any numerology on CODATA ratios, quark Koide as evidence, magnitudes from screening rules.

## Decisions waiting for you (no work depends on them being answered quickly)
1. **Stop the ZIP idea at "formula level"?** Evidence: compression of the corpus is tiny; recommended yes, keep the tools.
2. **Operator corpus (D11) instead of ATLAS as the next research object?** The filling operators are the nearest thing to a working "composition" idea; recommended: continue only along this line, with predictions that can fail.
3. **Better data.** Quark masses and the ionisation table are secondary sources; the Moseley energies are recalled. A primary-source pass (PDG, NIST) would make several probes citable.
4. **Name.** ATLAS collides with CERN's experiment; rename before any public release.
5. **Visibility.** The GitHub repository is private. Public release is your call.

## Since the first version of this page
- The analogy engine's headline count (25 cross-domain classes) was shown to carry no information about domains; with domains balanced the forms are more domain-specific than chance. This strengthens decision 1 (stop at formula level, keep the tools).
- Three errors of my own were found and corrected by controls (meter near-integer criterion, Moseley degeneracy, the cross-domain count), all recorded in `negatives.md`.
- The repository is on GitHub (private) with 28 pull requests (this one included), tags v0.1, v0.2, v0.3, iter-01.

## Since iteration 29 (iterations 30-38)
- Moseley with sourced energies (xraydb): the free-shift exponent is 2.065 for Z = 12..30 and drifts to 2.225 up to Z = 80; a fixed exponent 2 plus one extra term fits all windows better; its coefficient agrees within about 25% across three K lines and does not transfer to the L lines (iterations 35-36). It is an effective fit parameter, not a constant.
- All of this is one compilation; a primary table is the open item. Several registered gates failed (31, 32, 33 partly, 35, 36) and are recorded in `negatives.md`.
- Out-of-sample (iterations 40-41): the extra-term model beats the free power law by 3 to 20 times in both extrapolation directions, but misses the registered 0.3% / 0.5% levels (0.1-0.5% forward, 1.1-1.5% backward). The Moseley thread is closed until a primary table is available.
- Tags v0.4, v0.5, v0.6; 41 merged pull requests.

## Since iteration 41 (iterations 42-63)
- A critical review (`critical-review.md`) said the project was too multi-directional and studied formulas instead of what generates them. I took its one line of work: structure as description length (`definitions.md`), nulls written first, an independent corpus (the 100 Feynman equations of Udrescu and Tegmark plus their 20 bonus equations, with dimensions assigned by me).
- The headline finding of the old corpus (units fix 61% of laws) did not hold on the independent corpus (26%, below its null): withdrawn. New controlled results, all in `findings/`: laws compress by a small dictionary of shared pieces within one source (F005), exact limit relations between laws exist and are sparse (F006). The pieces found are textbook ones (Lorentz factor, Planck factor, Newton and Coulomb limits).
- What is **not** done and is where the explanation was expected: symmetry and equations of motion (layer 3b). A hand-written corpus of theory families (`corpus/families.py`, 21 entries) gave the limit finder its power check (recall 95%).
- A decision for you: a second independent source of formulas is the thing that would most strengthen F005 and F006; the only candidate without effort was a table I could not fetch (behind a reCAPTCHA), so it needs a file from you or a hand-curated list.
- Tags v0.4 to v0.7; 63 pull requests.

## What I would do next without further input
Continue with a free-shift grammar for law search, a clean-venv smoke run of all experiment scripts, a documentation consistency audit, then stop adding experiments until a decision on points 1-3.
