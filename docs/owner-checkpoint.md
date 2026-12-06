# Owner checkpoint (2026-12-06, refreshed after iteration 29)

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

## What I would do next without further input
Continue with a free-shift grammar for law search, a clean-venv smoke run of all experiment scripts, a documentation consistency audit, then stop adding experiments until a decision on points 1-3.
