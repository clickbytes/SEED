# Iteration 167 · exact mass bounds recover the synthetic targets

[Plan](iter-167.md) committed at `9e6b79f`; [script](../../experiments/2026-12-10-iter167/masked_search.py) and [full JSON results](../../experiments/2026-12-10-iter167/output-masked.txt). Probe 206. Run with `python experiments/2026-12-10-iter167/masked_search.py`.

The two sectors can be computed independently until the mixing calculation. Computing 320 up spectra and 180 down spectra leaves 2 to 8 feasible full assignments per synthetic target. An exhaustive cross-check found no lost three-unit hits on any of the 64 targets. The two sets share 32 plants; their counts should not be combined as independent evidence.

| Method after mass screening | Clean hits / 32 | Median calls | Perturbed hits / 32 | Median calls |
|---|---:|---:|---:|---:|
| REINFORCE | 32 | 502 | 32 | 502 |
| Uniform | 32 | 502 | 32 | 502 |
| Ordered mass bound | 32 | 501 | 32 | 501.5 |

Calls include the 500 single-sector evaluations. The positive instrument gate passed. No incremental contribution from policy learning was demonstrated against the two controls. The ordered bound is the appropriate baseline wherever the sectors separate. The agent got no real-data reward in this run. Both reserved physical measurements stay unused by selection. The result changes no prediction and leaves discovery status open.
