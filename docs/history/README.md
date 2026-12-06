# History ledger (iteration 109)

Data for the retrospective of iterations 110 and 111. Rubric and limits: [`../iterations/iter-109.md`](../iterations/iter-109.md). Results: [`../iterations/iter-109-report.md`](../iterations/iter-109-report.md).

| file | content |
|---|---|
| [ledger.csv](ledger.csv) | one row per iteration 1 to 108: title, outcome class, trigger, catcher, claim survival, and six mechanical text features (gate, null, independent, planted, post_hoc, erratum) |
| [errors.csv](errors.csv) | 22 error events: where introduced, where found, lag in iterations, what caught it |
| [../iterations/iter-110-report.md](../iterations/iter-110-report.md) | the analysis of the ledger (iteration 110) |

Built by `experiments/2026-12-07-iter109/` (`build_ledger.py` for mechanical fields, `classify.py` for the hand classification, `check_ledger.py` for the checks). Read these cautions before using any column:

- `outcome`, `trigger`, `catcher`, `claim_survives` are my reading of the reports, not measurements. `trigger` for iterations 64 to 108 is approximate (the owner's messages are not dated in the repository).
- `commit_time` is the latest commit that mentions the iteration, so it is not a duration and is unreliable for iterations that later reports cite.
- The mechanical features are word matches: a plan that says "no gate" still matches `gate`. They show how the text is written, not how the work was done.
