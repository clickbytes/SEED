# Iteration 248 · simultaneous lower-z and CKM width stress

Status: complete

At z ≥ 0.12, the original 216-combination mask remains certified when both original CKM half-widths are doubled. The largest certified width multiplier in the twelve-step boundary replay is 2.396240234375, so the simpler inner multiplier 2.3962, and all nested contractions, retain the same certificate. This requires the same measured-coordinate midpoints and fixed up-sector rotations. Neither the original joint gate nor independent input ranges or the heavy-mixing cap were enlarged.

| CKM half-width multiplier | Exceptional smaller-root ceiling | Full mask certified at z ≥ 0.12 |
|---:|---:|---|
| 0.90 | 0.113321191 | yes |
| 1.00 | 0.113700302 | yes |
| 1.10 | 0.114088857 | yes |
| 1.25 | 0.114689451 | yes |
| 1.50 | 0.115738092 | yes |
| 2.00 | 0.118016921 | yes |
| 2.396240234375 | 0.119999702 | yes |
| 2.396484375 | 0.120000974 | not certified |
| 3.00 | 0.123337113 | not certified |

Across each sign, the affine corner method bounds p and x on 64×64 transformed-coordinate cells. The exceptional ceilings follow from the vertex inequality; the mirror inequality, negative quadratic constants of the other 24 classes, and the two trace exclusions were recomputed separately on every scaled box. Only the vertex bound loses the full certificate at the upper bisection endpoint, for the two exceptional classes with ratio (cy−cx)/cy=1/2 and quark signs (+,+) and (−,+). The deterministic controls (2,048 draws and 16 geometric corners per sign) found no smaller root above the floor on either bracket endpoint. The largest sampled smaller-root value on the uncertified side was 0.0891643. This bracket locates a limit of the implemented certificate, not a physical threshold or a newly feasible branch.

Reproduce with `python experiments/2026-12-11-iter248/width_stress.py`. [Full output](../../experiments/2026-12-11-iter248/output-width.json).
