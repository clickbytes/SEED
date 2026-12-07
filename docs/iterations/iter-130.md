# Iteration 130 plan (2026-12-07): one statistics pass over the gated tests

Item 4 of [`../review-128.md`](../review-128.md), section 7. Two parts: nulls large enough to resolve the p-values the gates assumed, and one table of the gated tests with a correction for their number. Written and committed before any new draw.

## Part A: larger nulls (`experiments/2026-12-07-iter130/null130.py`)

The procedures are those of iterations 61 and 99, copied without change except: (i) more draws; (ii) every iteration over a Python set is sorted, because the review found that the null of iteration 99 changed from run to run despite its seed; (iii) each draw has its own generator, spawned from one seed (2026130), so that the draws can run in parallel and the result does not depend on the number of workers.

| test | finding | observed (stored) | null | draws now (before) | p-value reported |
|---|---|---|---|---|---|
| exact limit links | F006 | 4 links | popularity-preserving relabelling | 1,000 (15) | (1 + number of draws with at least 4 links) / 1,001 |
| exchange symmetry | F007 | 23 of 57 | occurrence-level reshuffle within dimension | 1,000 (100) | (1 + draws with at least 23) / 1,001 |
| scaling beyond units | F007 | 39 of 117 | the same reshuffle | 1,000 (100) | (1 + draws with at least 39) / 1,001 |
| coefficient and companion of pi | F008 | chi-square 20.8 | permutation of the coefficient classes | 100,000 (10,000) | (1 + permutations at or above) / 100,001 |

Gates:
- **S-G0 (instrument)**: the observed values come out as stored: 4 links, 23 of 57, 39 of 117, chi-square 20.8. If one does not, that test is reported as not reproduced and gets no p-value.
- **S-G1 to S-G4**: p < 0.01 for each of the four tests. This is the level the old designs could not resolve (15 draws give at best 0.06, 100 draws at best 0.01).

Reading fixed in advance: a test with p < 0.01 keeps its sentence and the resolution remark of the review is closed for it. A test with 0.01 <= p < 0.025 is recorded as "met at the 97.5% level only". A test with p >= 0.025 fails the gate it was reported to have met, and its finding file is changed. F006 is already "not replicated" on the second source; whatever comes out here concerns the first source only.

Known limit: the limit search of iteration 61 abandons a limit after 20 s of wall-clock time; under parallel load a slow limit may be dropped that a single run would keep. The observed count is computed once, alone, before the workers start.

## Part B: the table (`experiments/2026-12-07-iter130/table130.py`)

Every probe whose mode is "confirm", "test" or "replication", whose gate was reported as met, and whose result is a comparison with a null or an exact test. The list is fixed here by probe id: 088, 093, 094, 095, 100 (two gates), 101, 106, 108, 109, 111, 119, 120, 121, 135 (three gates), 140, 146, 150, 151, 152 (the Koide look-elsewhere, post hoc), 155 (T2). Rows 106, 135 take their p-values from Part A; 109 and 119 are the earlier runs of the tests repeated in 135 and are listed once, under 135.

P-value used for each row, in this order of preference: the p-value printed in the log; for "above every one of n null draws", the bound 1/(n + 1); for "above the 97.5th percentile" with no further information, the bound 0.025; for a z-score with no draw count, the normal tail.

Corrections, all three reported: Benjamini-Hochberg at a false-discovery rate of 0.05 over the rows of the table; Bonferroni over the rows of the table; Bonferroni over all probes in the log (169). The procedure is fixed here; the old p-values are already known to me, so for every row except the four of Part A this is a **post hoc tabulation**, not a test.

Reading fixed in advance: no finding is withdrawn on the strength of this table alone, because bounds are not p-values and the rows share one corpus. The table goes into the report and each finding file gets one line: its p-value or bound, and which corrections it passes. The limits to state: Benjamini-Hochberg assumes independent or positively dependent tests; failed gates are not in the table because no claim rests on them; the choice of rows is the rule above, applied by me.
