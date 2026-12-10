# Iteration 178 · the held-out CSD2 observables overlap

The [registered profile](iter-178.md) evaluated the 1,252 eligible points from all three mass sections. CP-reflected points had the same effective mass and opposite Jarlskog sign. All reconstructed phases and effective masses passed the unit-circle and triangle controls.

| Alignment | δ in degrees | mββ in meV | Free Majorana phase at the same masses and mixing, meV |
|---|---|---:|---:|
| 102 | 90.44–114.51 or 245.49–269.56 | 2.904–3.164 | 1.283–3.939 |
| 120 | 90.82–113.95 or 246.05–269.18 | 2.461–3.160 | 1.315–3.925 |

The rectangles overlap in each CP branch. A value from 2.461 up to 2.904 meV appears only in the 120 envelope on the registered grid, while most of the 102 interval is shared. These projections do not guarantee that any chosen pair of phase and effective mass is attainable. The continuous-angle profile, running and GUT matching could affect the boundaries. The atmospheric scale was fixed, and each effective mass rescales linearly with m3.

The union of the four bounding rectangles gives 7.77 coverage bits with the optimistic reference uniform on [0,360] degrees × [0,20] meV. This is neither a trial-adjusted evidence score nor a bound on all possible use of the joint correlations. The family has a previous action support larger than 2^17 and the physically conditioned mass reference is much narrower than [0,20] meV. Both points reinforce that this diagnostic is insufficient by itself for the greater-than-10 net-bit goal. Future independent data and robust continuous bounds remain required. [Original model and effective mass](https://arxiv.org/pdf/1808.09364).

Run `python experiments/2026-12-10-iter178/held_out.py`. [Full output](../../experiments/2026-12-10-iter178/output-profile.txt).
