# Iteration 166 · the quark hierarchy fails the training gate on the full registered grid

The [plan](iter-166.md) was committed at `d18034f` before the run. [Script](../../experiments/2026-12-10-iter166/flavour_rl.py) and [full JSON results](../../experiments/2026-12-10-iter166/output-rl.txt). Probe 205. Run from the repository root with Python and NumPy:

```text
python experiments/2026-12-10-iter166/flavour_rl.py
```

Each episode proposes two suppression factors and seven discrete choices. Singular-value decomposition of the two predicted Yukawa matrices gives four mass ratios and mixing coordinates at the Z mass. The policy sees six training discrepancies through a scalar reward. The learner, uniform sampler, synthetic instruments and exhaustive reference share the same decoder.

| Registered check | Outcome |
|---|---|
| Conventions and planted oracle | Identity and four CP quadrants passed. The oracle recovered all 16 planted output vectors. |
| G0, RL retrieval (at least 8 of 16) | 6 of 16 within three marginal log-error units. The equal-budget uniform sampler recovered 0 of 16. The policy failed its registered reliability requirement. |
| G1, maximum training residual at most 3 | Both RL and the exact search reached 20.054. The largest residuals were s12 (+20.054) and s23 (+20.035). All 28,800 assignments fail. |
| G2, conditional null p at most 0.001 | 120 of 2,047 re-searched nulls were at least as good. The add-one p is 121/2048 = 0.05908. |

Eight independent real-data policies each had 4,096 episodes, covering 14,942 distinct assignments together. Five reached the oracle optimum. The median best discrepancy was 20.054 for RL and 34.548 for uniform sampling. The full codebook uses about 14.81 bits to identify an assignment before charging the family. No candidate reached the evidence-accounting or prediction stage.

The reserved s13 and CP phase were not compared with the winner. The result rejects this bounded grid with these fixed Fourier coefficients at the registered tolerance. The decoder uses ratios within each sector, hence no top-mass prediction. The exact negative stands even though policy retrieval failed G0. Marginal input errors and a local hierarchical null limit interpretation. These scores carry no Gaussian significance. This run closes the family; it leaves the discovery goal open.
