# Iteration 356 · nonadditivity of phase-edge shifts

Status: complete

All eight crossed roots reached the original full numerical gate at the prescribed reactor edge. The reactor contribution analytically saturates unity. The lower phase edge ranges from 255.60713° to 256.79259° across the four combinations, and the upper from 258.34688° to 260.13051°.

The sum of separately fitted one-axis shifts differs from the direct two-axis solution by up to 0.00632° at the lower edge and 0.02539° at the upper edge. The sign changes with the product of the perturbation signs across the tested corners, so a separable additive approximation leaves a measurable numerical interaction in this model. These magnitudes refer to tested engineering choices and not an inference about actual data precision or feasibility between corners.

Reproduce with `python experiments/2026-12-11-iter356/crossed_edges.py`. [Full output](../../experiments/2026-12-11-iter356/output-crossed.txt).
