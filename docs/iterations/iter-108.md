# Iteration 108 plan (2026-12-07): documentation consolidation before the retrospective

Owner's request: document everything in the repository before going on, then work out from the history what makes results better, over a few iterations. Plan for the four iterations:

| iteration | content | deliverable |
|---|---|---|
| 108 | consolidate the documentation | `docs/README.md` (index), `docs/timeline.md`, refreshed `owner-checkpoint.md`, status banners on historical pages, changelog v0.16, an audit rule |
| 109 | build the history ledger: one row per iteration, with classification rules written before they are applied | `docs/history/ledger.csv`, rules in the plan |
| 110 | analyse the ledger: what preceded corrections and withdrawals, what caught each error | `docs/history/analysis.md` |
| 111 | conclusions as rules, checked against the history | `docs/lessons.md`, additions to `docs/methodology.md` |

Gates for this iteration (checked by `scripts/audit_docs.py` and the tests): every page in `docs/` and `findings/` is linked from `docs/README.md` or `findings/README.md`; every historical page carries a status banner pointing to its current replacement; the audit and the 101 tests pass; the changelog has an entry for every tag (v0.7 to v0.17).
