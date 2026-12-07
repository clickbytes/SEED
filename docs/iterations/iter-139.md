# Iteration 139 plan (2026-12-07): the F005 nulls at 5,000 draws

Item 4 of [`../review-128.md`](../review-128.md), the part left open in iteration 130: every F005 row of the table of gated tests is a bound set by 100 to 200 null draws (rows 093, 094, 095, 100a, 100b, 101, 108 and 155; [`iter-130-report.md`](iter-130-report.md)). The owner asked for this rerun on 2026-12-07; an earlier draft (2,000 draws, incomplete) was stopped by the owner and is not used. Written and committed before the rerun.

## What is rerun

The original scripts are executed unchanged except for two text substitutions:
- the number of null draws;
- one appended statement after each null array, which records the observed value and the null array.

| row | script | statistic (as originally printed) | original draws |
|---|---|---|---|
| 093 | `experiments/2026-12-06-iter47/iter47.py` | compression ratio (a) and (b), uniform and popularity-preserving relabelling | 200 each |
| 094 | `experiments/2026-12-06-iter48/iter48.py` | bits saved by the greedy dictionary, readings (a) and (b) | 100 each |
| 095 | `experiments/2026-12-06-iter49/iter49.py` | bits saved on all 100, (A) template representatives, (B) without subsumed | 100 each |
| 100a, 100b | `experiments/2026-12-06-iter54/iter54.py` | shape-level saving (gate 1) and transfer to the 20 bonus formulas (gate 2) | 100 each |
| 101 | `experiments/2026-12-06-iter55/iter55.py` | transfer to the own corpus, whole and held-out half | 100 each |
| 108 | `experiments/2026-12-06-iter64/iter64.py` | leave-family-out steps 0 to 6 | 60 each |
| 155 | `experiments/2026-12-07-iter122/battery122.py`, function `q_t2` (gated part only) | transfer of the Feynman dictionary to the QUDT trees | 100 |

Wrapper: `experiments/2026-12-07-iter139/f005nulls139.py`. Output: `output-f005nulls139.txt`. The scripts run in parallel, one process each.

## Number of draws

**N = 5,000 per null.** The smallest attainable p is then 1/5,001 = 0.0002, below the strict threshold over the log (0.05 / 178 probes = 0.00028).

The original scripts were timed at their own sizes before this plan; timing is not a statistic. Any script whose projected time exceeds 6 hours gets the largest N with a projected time under 6 hours, provided that N is at least 3,600 (smallest p 0.00028). The N of each row is printed in the output.

## Gates (instrument)

- **F-G0.** The observed value of every statistic equals the value recorded in its original output file. The observed value does not depend on the number of draws. If one differs, that row is not read.
- **F-G1.** The mean of each new null lies within 3 standard errors of the original 100- or 200-draw mean. This checks that the null is the same null; a failing row is reported and not read.

## Statistic and reading fixed in advance

For each statistic, p = (1 + number of draws >= observed) / (N + 1).

Rows are placed at three levels:
- the table-wide Bonferroni of iteration 130 (0.0024);
- the Bonferroni over the probe log at this date (0.05 / 178 = 0.00028);
- 0.025 (the original gates).

The **gated** statistic of each row is the one the original verdict rests on:
- 093: the popularity-preserving null, readings (a) and (b);
- 094: reading (b);
- 095: all three subsets;
- 100a and 100b: as named;
- 101: the held-out half;
- 108: step 0;
- 155: the gated transfer.

The other statistics are reported as described.

Reading:
- If every gated F005 statistic reaches 0.00028, the record changes to "F005 passes the strict correction over the log". The iteration 130 table and `findings/F005` are amended to match.
- Rows that do not reach 0.00028 are named with their p-values. If a gated statistic now exceeds 0.025, the original gate is reported as not reproduced at the larger null.

Records: probe 179, summary item 57, the iteration 130 report (a note), `findings/F005`, review-128 item 4.
