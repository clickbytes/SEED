# Iteration 126 plan: report, audit extension, closing

Written before the work. No computation.

1. `docs/report.md`: the three questions, the results with scope and strength, the ladder of necessity, negatives and corrections with how each was found, where each claim lives, the stopping rule and the watch list.
2. Audit extension: every `experiments/...` path named in `docs/report.md` must exist; a test with a planted missing path must fail it.
3. Stopping rule written in the report; README answer unchanged in substance, link to the report added.
4. Stale statements corrected in `docs/summary.md` (items 33 and 34 predate the erratum of iteration 115 and the thresholds of iteration 125).
5. CHANGELOG v0.25, tag v0.25, project memory updated.

Gate: `scripts/audit_docs.py` clean and all tests pass before the merge and the tag.
