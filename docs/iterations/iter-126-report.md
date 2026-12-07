# Iteration 126 report (2026-12-07): closing

Plan: [`iter-126.md`](iter-126.md). No computation; the work is documentation and checks.

- **Report:** [`../report.md`](../report.md) (one document for a new reader).
- **Audit extension:** `report_path_problems` in `scripts/audit_docs.py` checks that every `experiments/...` path named in the report exists; `tests/test_docs_audit.py` plants a missing path and requires one finding. 109 tests.
- **Stale statements:** items 33 and 34 of the summary now point to the erratum of iteration 115 and to the thresholds of iteration 125.
- **Stopping rule:** in section 6 of the report: no new numerical searches on the inputs without a trigger; the triggers are listed.
- **Closing:** CHANGELOG v0.25 and tag v0.25.

Limits: the report summarises the records and adds nothing; where the records are weak (prior art from search summaries, the deuteron at one lattice spacing, the figure read by eye) it says so.
