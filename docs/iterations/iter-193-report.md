# Iteration 193 · the strict strong-CP restriction spoils the fitted CSD2 benchmark

The [registered test](iter-193.md) adds bare θ=0 and no compensating coloured determinant, axion or matching phase to the displayed CSD2 texture. In that basis the up determinant is real and the down determinant carries the phase γ up to a real sign. Thus imposing zero physical strong-CP angle requires a real charged-lepton correction in the reduced model. Both possible real signs were included. This is a result for the specified extension of the model. [Yukawa textures](https://arxiv.org/pdf/1808.09364) · [Physical strong-CP angle](https://onlinelibrary.wiley.com/doi/full/10.1002/andp.202300106).

| Alignment | Best free-phase gate | Gate at 0° | Gate at 180° | Nearest feasible free phase to 0° or 180° found |
|---|---:|---:|---:|---:|
| 102 | 0.87955 | 5.40700 | 2.81452 | 60.85° |
| 120 | 0.88997 | 4.60102 | 6.55696 | 79.61° |

Gate ≤1 means all observables pass their registered tolerances. The positive controls passed in all seeds. Neither fixed sign reached the gate despite continuously refitting mass ratio, neutrino phase, quark coordinates and reciprocal matching deformation. The distance column gives feasible witnesses found by optimization and does not prove a global lower bound. The fixed-phase misses are likewise optimizer results. They motivate checking the phase restriction analytically before spending further RL trials on this strict extension.

An axion or a specific construction in which a coloured determinant compensates the down phase changes the premise. The existing neutron EDM constraint motivated the restriction and was not a new independent measurement. There are no new evidence bits or sealed rows. Run `python experiments/2026-12-10-iter193/strong_cp.py`. [Full output](../../experiments/2026-12-10-iter193/output-cp.txt).
