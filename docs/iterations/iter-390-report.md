# Iteration 390 report · equal-budget interval lookahead

Status: complete

Probe 429 used the same strongest alternate, fixed 317 target, contractor and per-chart box-evaluation caps as 387. The new policy tested both children of up to three candidate midpoint partitions. It selected the partition rejecting the most children, counted every speculative evaluation, and retained every unexpanded region in the covering.

| Alignment | Orientation | Box evaluations each | Speculative evaluations | Fixed vs. lookahead remaining cover volume |
|---|---:|---:|---:|---:|
| 102 | + | 5,495 | 3,662 | 9.003% → 14.355% |
| 102 | − | 5,487 | 3,656 | 9.082% → 14.404% |
| 120 | + | 5,447 | 3,630 | 8.618% → 14.307% |
| 120 | − | 5,423 | 3,614 | 8.539% → 14.233% |

Lookahead returned fewer terminal boxes (597–613 versus 1,399–1,488), but they were coarser. As a fraction of the same initial reduced chart, the unresolved covering was larger in every case. The volume is computational workload, not a physical probability or volume of feasible points. No chart closed. At this budget the tested lookahead is not useful compared with the fixed schedule. This result does not decide the physical feasibility of the operator. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter390/lookahead_cover.py`. [Full output](../../experiments/2026-12-11-iter390/output-lookahead-cover.txt).
