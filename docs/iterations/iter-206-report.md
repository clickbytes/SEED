# Iteration 206 · both CP half-circles exist at zero matching mismatch

Status: complete

The [registered inverse](iter-206.md) rewrites the charged trace in terms of the measured double mass ratio. It determines the real seed entry from a quadratic and retains both roots. All three original feasible witnesses were recovered algebraically, and forward recomputation verified the selected double mass ratio. This search explicitly sets the extra relative charged-lepton matching phase to zero.

| Operator | Alignment | Best gate in first half | Best gate in second half | Second-half phase at that witness |
|---|---|---:|---:|---:|
| (3,1/2,3/2) | 120 | 0.93183 | 0.95615 | 245.80° |
| (6,2/3,9/2) | 120 | 0.91778 | 0.99645 | 244.26° |
| (6,2/3,9/2) | 102 | 0.92037 | 0.99741 | 244.92° |

A gate at most one satisfies the original joint tolerances. The positive-root witnesses show constructively that the earlier search missed allowed points in the second CP half-circle. Both half-circles survive even under the shared matching assumption. They need no extra matching phase. The other quadratic root did not yield a valid model in this numerical search. The second-half witnesses use the same CKM orientation convention as 200 and preserve the tree-level determinant structure.

This revises the numerical picture in [200](iter-200-report.md) and [201](iter-201-report.md). The latter established that a small mismatch suffices; the new witnesses show that such a mismatch is unnecessary for these three components. The effective-mass follow-up first profiled the original components in [207](iter-207-report.md), then found numerical degeneracy between the two alignments in the expanded catalogue in [214](iter-214-report.md) and [215](iter-215-report.md). No current data were treated as a newly collected independent confirmation.

Reproduce with `python experiments/2026-12-11-iter206/condition_q.py`. [Full output](../../experiments/2026-12-11-iter206/output-conditioned.txt).
