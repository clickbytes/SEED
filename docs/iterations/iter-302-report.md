# Iteration 302 · charged completion at fixed 255-degree kinematic crossings

Status: complete

The 289 inverse-Gram solver verified an alignment-102 witness at every tested fixed 255° kinematic crossing with the 3.000 meV target and shared normalization. The best attained 120 results exceeded the unaltered full compatibility threshold and the heavy-mixing cap. The smallest 120 excess was 0.00287121 in the combined epigraph objective at r=0.0297.

| Ratio | sin²θ₂₃ | Atmospheric scale (eV²) | 102 verified objective | Best attained 120 objective | 120 heavy mixing |
|---:|---:|---:|---:|---:|---:|
| 0.0290 | 0.444783215 | 0.002553055491 | 0.975726174 | 1.004146923 | 2.008293846 |
| 0.0294 | 0.444440697 | 0.002519904734 | 0.976374934 | 1.003406349 | 2.006812698 |
| 0.0297 | 0.444184943 | 0.002495546713 | 0.976860837 | 1.002871207 | 2.005742414 |

The r=0.0294 point was added via the preregistered follow-up. All three are inside the separately published scalar intervals used in 271. These fixed-point optimization results establish numerical attainment for 102. They do not establish impossibility for 120, or joint compatibility with the NuFIT data. The paired verification at phases near but above 255° in 289 remains a distinct result.

Reproduce with `python experiments/2026-12-11-iter302/fixed_phase_completion.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter302/output-fixed-phase.json).
