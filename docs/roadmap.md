# Roadmap

> **Status (2026-12-07):** Stage numbering follows the original concept; the stages were replaced by the ladder in [verdicts.md](verdicts.md) and later by the findings in [findings/](../findings/README.md). Current state: [summary.md](summary.md).


Stage numbering follows the concept note. Status is honest, not aspirational.
How the work is steered: [`research-strategy.md`](research-strategy.md). The
execution graph for pass one: [`plan.md`](plan.md); the graph of possibilities for pass two: [`next-steps.md`](next-steps.md). Conclusions so
far: [`verdicts.md`](verdicts.md). Iterations: [`iterations/iter-01-report.md`](iterations/iter-01-report.md) (and the graph of the next ones).

| # | Stage | Done when | Status (2026-12-06) |
|---|---|---|---|
| 1 | Define the problem and the levels of success | Explicit definitions of simplification, prediction, unification | **done**: `methodology.md`, `research-strategy.md` |
| 2 | Literature review and competing formalisms | The real gap, if any, is identified | **partial**: `prior-art.md`, eight searches, abstracts only; ATLAS, D5-D9 not searched |
| 3 | Minimal corpus of equations and data | Sources, units, regimes, uncertainties, train/test split | **partial**: 166 entries, all dimension-checked and scoped; sources still read "standard"; CODATA 2022 in `data/`, registry migrated; frozen train/held-out split v1 (`seed.split`, `data/splits/`); 24 internal-consistency derivations in `tests/test_corpus_consistency.py` |
| 4 | Baseline: dimensional analysis and subexpression compression | Known examples reproduced, no discovery claimed | **done**: `seed.buckingham`, `seed.determinacy`, `seed.mining`, `seed.metrics`; result in `verdicts.md` |
| 5 | Search for a shared metafunction | Ranked candidates with full description cost | **not started**; gated by the meter and by the determinacy result (formula-level stop rule triggered, decision pending) |
| 6 | Object-signature prototype | Inputs and predicted properties strictly separated | **partial**: schema plus leakage guard; shell-filling operators in `seed.atlas.shells` (atoms 35/36 multiplicities, diatomics 8/8 with one external input, nuclei fail leak-free) |
| 7 | Composition-operator prototype | Tested on small, well-defined systems | **partial**: additive baseline fails as designed; Madelung operator reproduces atomic closures and predicts ionisation-energy sign changes up to Z = 54 (74-86%), not beyond; nuclear models fail |
| 8 | Structure and magnetism validation | Separates states and structures of similar composition | **partial**: spin multiplicity and paramagnetism come out of the filling operators for atoms and diatomics; no solid or ferromagnet |
| 9 | Cross-scale transfer | Tests on unseen families | **not started** |
| 10 | Corpus to 1000 equations | Coverage, compression, accuracy report | **not started**: at 166; growth is only worthwhile if the owner rejects the stop rule |
| 11 | Falsification and failure analysis | Explicit counterexamples, limits, baseline comparisons | **partial**: `verdicts.md`, `negatives.md`, `probes.md` (63 rows), recall curves for the law search and the meter |
| 12 | Direction assessment | Continue, narrow, or drop | **first pass in `verdicts.md`**; decisions listed there await the owner |

## Tools added in the 2026-12-06 pass

| Tool | Module | CLI |
|---|---|---|
| determinacy: how much of a law is units | `seed.determinacy` | `seed determinacy` |
| analogy: shared forms in different symbols | `seed.analogy` | `seed analogy` |
| numerology meter: chance-calibrated formula search | `seed.meter` | `seed meter` |
| parameter ledger and dependency graph | `seed.ledger` | `seed ledger` |
| CODATA reader | `seed.codata` | (used by the above) |

Prototypes in `experiments/2026-12-06-directions/` are kept as the historical
record; the package versions supersede them.

## Next, if the owner confirms the verdicts

1. Decide D11 (operator-level corpus) against moving to ATLAS composition.
2. Second prior-art pass: determinacy novelty, ATLAS-side formalisms, D5-D9.
3. Replace unsourced ledger values from the PDG (the web tool did not return
   it; needs a manual source).
4. A held-out split for the corpus, before any search is ranked on it.
