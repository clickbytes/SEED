# Iteration 396 report · centered interval down-ratio comparison

Status: complete

Probe 435 tightened the down trace/determinant invariant for 102 with positive J at the second exact 317 target. In each reduced box \(X\), it intersected the natural enclosure of \(T\) with \(T(m)+\sum_i\partial_iT(X)(X_i-m_i)\), where \(m\) is the box center and interval differentiation bounds each derivative along the full box. It uses this mean-value enclosure only when the determinant stays positive by the interval test. Operations are rounded outward and the prior fixed projector inputs remain padded as in 385.

| Operator | Natural vs. centered terminal boxes | Natural vs. centered evaluated boxes |
|---|---:|---:|
| \((9/2,3,2/3)\) | 1,475 → 630 | 5,495 → 3,871 |
| \((3,9/2,1/6)\) | 700 → 531 | 3,451 → 3,249 |

For the strongest alternate, the centered invariant tightened 3,746 of the 3,871 covered evaluations. In the fixed tree its down-ratio contractor recorded 612 rejects instead of 186, although rejection counters can overlap, and the number of terminal boxes fell by 57.3%. Neither chart closed. The six independently replayed archive controls passed, including the viable operator. The comparison holds depth and input scope fixed, not arithmetic cost per evaluation, which is higher for interval derivatives. No global exclusion or independent evidence increment.

Reproduce with `python experiments/2026-12-11-iter396/centered_ratio.py`. [Full output](../../experiments/2026-12-11-iter396/output-centered-ratio.txt).
