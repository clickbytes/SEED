# Iteration 203 · reciprocal CSD2 branch fails the atmospheric gate

Status: complete

The [retrospective reproduction plan](iter-203.md) checks the larger root of the CSD2 squared-mass-ratio quadratic. The product of its two amplitude roots is 4/25. A first-two-family charged-lepton rotation leaves the heaviest-state tau probability unchanged. With the reactor probability inside the registered window, the atmospheric squared sine is therefore fixed by that tau probability.

| Alignment | Larger-root enclosure of sin²θ23 | Registered gate |
|---|---:|---:|
| 102 | 0.13364–0.24009 | 0.438–0.502 |
| 120 | 0.95928–0.98993 | 0.438–0.502 |

The table rounds interval results outward. The interval calculation covers the whole stated mass-ratio and phase box. Independent SVD confirmed the mass ratio and projector formula at 4,096 samples per alignment. Both enclosures are disjoint from the atmospheric gate. The result requires the rank-two texture and the specified charged-lepton rotation, and records the existing chat calculation without booking evidence bits.

Reproduce with `python experiments/2026-12-11-iter203/reciprocal_branch.py`. [Full output](../../experiments/2026-12-11-iter203/output-reciprocal.txt).
