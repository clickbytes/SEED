# Iteration 109 report (2026-12-07): the history ledger

Plan: [`iter-109.md`](iter-109.md) (rubric and limits written before the classification). Data: [`../history/`](../history/README.md). Scripts and outputs: `experiments/2026-12-07-iter109/`. Probe 143. No claim is made here; this iteration builds the data for iteration 110.

## What was built

- `ledger.csv`: 108 rows (iterations 1 to 108); 107 have a report, iteration 39 has neither plan nor report and is marked `none`.
- `errors.csv`: 22 error events with where each was introduced and found. Event E05 is placed at iteration 0 because the original analogy count predates the iteration series.

## Counts (hand classification, rubric of the plan)

| outcome | rows |
|---|---:|
| confirmed (a registered gate or control met) | 42 |
| gate_failed (a gate registered for a hoped-for result not met) | 22 |
| infrastructure (tools, documentation, data) | 18 |
| corrected (an earlier claim or the instrument found wrong) | 10 |
| negative (nothing found, reported with power) | 9 |
| descriptive (counts, maps) | 6 |
| none (no report) | 1 |

Mechanical text features, rows with the feature in plan or report: gate 94 of 108, null 63, independent-data wording 69, planted 24, post hoc 11, erratum-type wording 24.

Catchers of the 22 error events: rereading the output 14, null or control 4, independent data 2, held-out data 1, audit script 1. None was first caught by the owner or by a review comment as recorded in the repository (the owner's questions triggered iterations, but the repository does not record an error that the owner alone spotted).

## Checks on the classification, as the plan required

- **Keyword rule against my reading.** The rule from the plan fires on 46 reports (the rest contain none of its words) and agrees with my class on 32 of them (70%). The rule over-calls `corrected`: 16 reports mention withdrawn, narrowed, erratum or retract, but only 7 of them are iterations whose own result is a correction (the others cite an earlier correction). So the ledger rests on reading, and a purely mechanical outcome column would be wrong about one row in three. The analysis in iteration 110 will use the hand classes and say so.
- **Re-read of 20 random rows** (seed 20261207: 2, 4, 11, 14, 19, 20, 30, 39, 40, 41, 43, 69, 76, 78, 82, 83, 86, 90, 101, 104). I changed none of the 20 outcome classes. Two are doubtful and left as classified: iteration 83 (gate met, result "adds nothing": could be read as `confirmed` or `negative`; kept `negative`) and iteration 2 (recorded as pass, later withdrawn in iteration 3 for one node; kept `confirmed` with `claim_survives = narrowed`). Iteration 78 is `gate_failed` although its report also found a flaw in its own null; the flaw is listed in `errors.csv` (E13).

## Failures and limits of this iteration

- The `trigger` column for iterations 64 to 108 is reconstructed from the order of the owner's messages in the conversation, not from a dated record. Treat it as approximate.
- `commit_time` turned out unreliable (iteration 1 appears later than iteration 2) because it takes the latest commit mentioning the iteration. It must not be used for durations; iteration 110 will use order, not time.
- The error list is the errors that were written down. An error that was never found cannot be in it, so any statement about "what catches errors" is about recorded catches only.
- 108 rows, one project, one analyst, one owner steering; later iterations respond to earlier ones, so the rows are not independent.

## Next

Iteration 110 analyses the ledger: what preceded corrections, which step caught each recorded error, whether results with an independent-data step survived longer than results without one, with the limits above stated first. Plan written before the analysis.
