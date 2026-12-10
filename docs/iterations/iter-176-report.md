# Iteration 176 · no eligible finite-grid CSD2 configuration

The [registered comparison](iter-176.md) evaluated all 207,360 grid points. Both alignments yielded zero eligible points at a maximum of two heuristic widths per coordinate. The exhaustive minimum log loss was 1.37817. Its observables (solar, atmospheric and reactor squared sines, splitting ratio) were (0.30462, 0.45585, 0.023809, 0.028868). The reactor and splitting-ratio deviations were each about 2.3 widths. The Dirac phase and effective Majorana mass never entered the reward.

| Policy | Queries per seed | Eligible seeds | Median best loss |
|---|---:|---:|---:|
| Factorized REINFORCE | 1,536 | 0/12 | 2.20528 |
| Uniform | 1,536 | 0/12 | 2.06968 |

Unitarity and the shared tau invariant passed over the grid. A second process reproduced all saved values. The finite support and rounded marginal widths limit the physical interpretation. In particular, conditioning the subordinate amplitude continuously on the mass ratio would remove the risk of missing a viable point between the registered amplitude values. A later policy can spend its calls on the phase and charged-lepton parameters after that conditioning, with uniform sampling on the same conditional space as a control.

This reduced CSD2 scan uses the texture directly at low energy. The published GUT fit includes matching and running. A locally Gaussian diagonal reward neither replaces an experimental likelihood nor measures evidence bits. No sealed forecast was selected. [Model](https://arxiv.org/pdf/1808.09364) · [NuFIT reference](https://www.nu-fit.org/node/309).

Run `python experiments/2026-12-10-iter176/csd2_policy.py`. [Full output](../../experiments/2026-12-10-iter176/output-policy.txt).
