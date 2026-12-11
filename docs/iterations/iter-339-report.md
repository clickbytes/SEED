# Iteration 339 · scalar-face response to a heavy-mass perturbation

Status: complete

At central light mass and the two scalar faces, all four natural-threshold roots and their forward replays pass. The largest direct endpoint residual is (4.29×10^{-16}). Below are log shifts relative to the unperturbed root at the same face.

| Log scalar face | Log heavy-mass shift | Verified cutoff shift | Verified portal shift |
|---:|---:|---:|---:|
| −0.05 | −0.002 | −0.00643972 | −0.000120089 |
| −0.05 | +0.002 | +0.00646709 | +0.000120577 |
| +0.05 | −0.002 | −0.00644009 | −0.000120113 |
| +0.05 | +0.002 | +0.00646746 | +0.000120602 |

With scalar and light masses fixed, the central linear cutoff and portal sensitivities to log heavy mass are 3.22661 and 0.0601690. The nonlinear shifts differ from these central predictions by at most (1.43×10^{-5}) for the cutoff and (2.64×10^{-7}) for the portal. The two faces shift together: for a common mass perturbation their portal gap changes by less than (2.5×10^{-8}) in log coordinates. Relative to the original center, the most negative and positive attained log portals are −0.00073505 and +0.00073136. Both stay inside the older ±0.001 targets at the central light mass. This is a finite perturbation check of the local contacts and does not address simultaneous shifts in light mass or disconnected roots.

Reproduce with `python experiments/2026-12-11-iter339/face_mass.py`. [Full output](../../experiments/2026-12-11-iter339/output-face-mass.txt).
