# Iteration 254 · analytic lower z bound from the retained inverse roots

Status: complete

All 27 retained classes satisfy **z ≥ 0.14766331** over the original forward-gate CKM rectangle and the registered Q and down mass-ratio intervals. The principal class (3, 9/2, 1/6) separately satisfies **z ≥ 0.17334501**. The all-class minimum lower bound is for (3, 2, 1/2). The bound is derived on a superset before requiring the mixing cap or any neutrino target. It covers both alignments because the inverse used here is in the quark and Q sector.

The polynomial is A t² + B t + C = 0 with A = H₁₁, B = 2c_y Re H₁₂ and z = (c_x − c_y)/t. For the 24 ordinary positive-t classes, C < 0 and B > 0 throughout. The largest possible positive t in each cell follows by taking the smallest A and B and largest −C in A t² + B t = −C. For the other three ordinary classes, C > 0 and the retained larger root is negative wherever real. Rationalizing it gives

    z = (c_y − c_x) [B + sqrt(B² − 4AC)] / (2C).

Use the lower B, upper A and C, and truncate the discriminant lower bound at zero since the formula applies to real roots. The cellwise bounds come from the affine CKM coordinates of 244 and outward guards. The controls covered 2,048 draws plus 16 boundary points per sign and all classes with no sampled violations. The smallest sampled value over the catalogue was 0.14770147.

The 248 certificate excludes the other roots and mirror for z ≥ 0.12. And the original forward gate still restricts both CKM inputs to the original rectangle inside the expanded geometric box from 251. Under these assumptions the whole extension from z ≥ 0.13 to z ≥ 0.12 adds no feasible solutions, independently of target observables. The result says nothing about z below 0.12, removing the original CKM gate, or allowing roots outside the certified mask.

Reproduce with `python experiments/2026-12-11-iter254/lower_z.py`. [Full output](../../experiments/2026-12-11-iter254/output-lower-z.json).
