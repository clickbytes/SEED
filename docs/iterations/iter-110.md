# Iteration 110 plan (2026-12-07): analysis of the history ledger

Data: [`../history/ledger.csv`](../history/ledger.csv) and `errors.csv` (iteration 109). Everything here is descriptive; one project, one analyst, rows not independent. Questions, measures and the one hand-made list are written before any number is computed.

## Questions and measures

**A. Do claims survive a test on new data?** The list R of iterations that were registered tests of an earlier claim or rule on data not used to find it (written now, from the plan titles): 6, 8, 23, 30, 40, 41, 46, 53, 55, 74, 75, 76, 87, 91, 92, 94, 99, 101. Measure: in R, the share of rows whose class is `confirmed`, against the same share among all other rows with class in {confirmed, gate_failed, corrected}. Permutation test of the label (10,000 shuffles), one-sided "R lower". Expectation written now: R is lower (a rule fitted to its region fails outside it, as iteration 23 noted).

**B. How long do errors live, and what ends them?** From `errors.csv`: median lag (found minus introduced) overall and by catcher; share found within 1 iteration. Expectation: errors caught by rereading the output are caught within 1 iteration; the long-lived ones (lag over 5) are ended by a null, independent data, or a held-out test.

**C. Trend.** Share of `gate_failed` + `corrected` among rows with class in {confirmed, gate_failed, corrected, negative}, in blocks 1-36, 37-72, 73-108. Expectation: no clear fall, because later iterations test harder claims; reported either way.

**D. Does a null in the plan go with a claim that stays?** Among `confirmed` rows only: share with `claim_survives = yes` for rows with the mechanical feature `null` against rows without it (Fisher exact, two-sided). The feature is a word match, not a verified control; the result is reported with that warning and is not used alone to draw a rule.

**E. What came just before a correction?** For the 10 `corrected` rows: class of the preceding iteration and of the three before. Reported as counts; compared with the overall class frequencies (expected share if unrelated).

## Reading rule

A pattern is carried to iteration 111 as a candidate rule only if it is stated in the plan above and appears in the data in the direction expected, with the limits written in the report. A pattern that appears only after looking is labelled post hoc and is carried as a question, not a rule.
