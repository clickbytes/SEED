# Iteration 130 report (2026-12-07): larger nulls and one table of the gated tests

Plan: [`iter-130.md`](iter-130.md), committed before any draw (commit be165ac). Scripts and outputs: `experiments/2026-12-07-iter130/` (`null130.py`, `table130.py`, `output-null130-f006.txt`, `-f007.txt`, `-f008.txt`, `output-table130.txt`). Probes 170 and 171. Item 4 of [`../review-128.md`](../review-128.md), section 7. No finding changes status.

## Part A: nulls large enough to resolve the p-values

| gate | test | observed (reproduced, S-G0 met) | null | p | gate |
|---|---|---|---|---|---|
| S-G1 | F006, exact limit links, first source | 4 links | 1,000 relabellings: 976 give 0, 15 give 1, 4 give 2, 5 give 3; maximum 3 | **0.0010** (none reaches 4) | met |
| S-G2 | F007, exchange symmetry | 23 of 57 | 1,000 draws: mean 9.78, sd 2.18, 97.5th 14, 99th 15, maximum 16 | **0.0010** | met |
| S-G3 | F007, scaling beyond units | 39 of 117 | 1,000 draws: mean 30.73, sd 2.20, 97.5th 35, 99th 36, maximum 39 | **0.0020** (one draw reaches 39) | met |
| S-G4 | F008, coefficient of pi against its companion | chi-square 20.8 on 35 nodes | 100,000 permutations: 115 at or above | **0.0012** | met |

All four stated p-values are below the 0.01 that the old designs (15 and 100 draws) could not resolve. The observed values of the earlier iterations came out unchanged (S-G0). The null of iteration 99 had changed from run to run in the review; here every draw has its own generator spawned from one seed, so these numbers repeat. (A permutation test on the same table with other seeds gave 0.0011 to 0.0013, so the third digit of the F008 value is not meaningful.)

Reading, as fixed in the plan: the four tests keep their sentences, and the remark of the review that their nulls could not resolve small p-values is closed for them. F006 stays "not replicated" on the second source (iteration 122); this result concerns the first source only.

## Part B: the table

21 rows (rule for the choice of rows and for each p-value in the plan). Full table in `output-table130.txt`. Summary:

| | rows | which |
|---|---|---|
| p-values (computed here or printed) | 9 | 088 (F001, since withdrawn), 106, 135a, 135b, 135c, 150, 151, 152; part A for 106 and 135 |
| bounds set by the size of the null | 12 | 093, 094, 095, 100a, 100b, 101, 108, 111, 120, 155 (100 or 200 draws, so at best 0.01 to 0.005 or 0.025); 121, 140, 146 (printed "< 0.0001") |

Corrections:

| rule | threshold | rows that pass |
|---|---|---|
| Benjamini-Hochberg, false-discovery rate 0.05, 21 rows | up to 0.05 | all 21; this is uninformative, because every row is at or below 0.036 |
| Bonferroni over the table | 0.0024 | 10: 088, 121, 140, 146 (bounds below 0.0024), 106, 135a, 135b, 135c, 151, 152 |
| Bonferroni over all 169 probes of the log | 0.0003 | 4: 088, 121, 140, 146 |

What this says:

- **Pass at every level, with a bound that is itself small:** F008's association of pi with epsilon, G and h (rows 121, 140, 146). These rest on 10,000 permutations or an exact test, and the log's "p < 0.0001" is all that is known.
- **Pass over the table, not over the log:** the four rows of part A (F006, both F007 tests, F008's coefficient test), the operator-dimension ranking (151) and Koide's look-elsewhere (152, post hoc, 20,000 sets). With 169 probes the strict threshold is 0.0003, and a test with 1,000 draws cannot reach it; with 100,000 permutations F008's coefficient test gives 0.0012 and does not either.
- **F005 cannot be placed at the strict levels with the present nulls.** Every F005 row (093 to 108, 155) is a bound of 0.005 to 0.025 set by 100 to 200 draws. The effect is large (826 bits against a null of 4; 261 nodes against 107), so the p-value is probably far below any of these thresholds, but that is not shown by the data in the repository. A rerun with at least 5,000 draws would show it: it was drafted and **not run** (the owner interrupted the tool call), so it stays open.
- **Does not pass the table-wide Bonferroni:** H-conic (row 150, p = 0.036). The log already called its gate "marginal"; this agrees.
- Failed gates (F001 withdrawn, F006 on QUDT, F007 on Wikipedia and QUDT) are not in the table, because no claim rests on them.

## Limits

The 21 rows are the rule of the plan applied by me; rows share one corpus (the 100 Feynman formulas and its bonus part), so they are not independent and Bonferroni is conservative while Benjamini-Hochberg's independence assumption is not met in letter. Twelve rows are bounds, not p-values. For every row except the four of part A this is a post hoc tabulation. The p-value of row 152 is post hoc by the log's own label. Nothing in this table bears on what is *true* about physics; it bears on how surprising the corpus statistics are against their nulls.
