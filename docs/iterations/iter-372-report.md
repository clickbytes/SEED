# Iteration 372 · interval phase bounds conditioned on ee

Status: complete

At each archived mixing anchor, split the massive-column phase displacement into 4,096 outward half-angle intervals. Within each interval use the exact ee magnitude constraint to isolate the new first-column factor as a cosine and two possible signed sines, retaining both signs. The rational half-angle caps 0.132, 0.268 and 0.415 contain displacements of 15°, 30° and 45°. Coefficients are enclosed in the specified padded boxes around the archived reconstructions. The zero-displacement direct solutions are also enclosed.

The conservative minimum 120-minus-102 eμ separation across both anchors is **1.59 meV at m1=3 meV** and **1.80 meV at m1=5 meV** for displacements through 45°. At 30°, the respective bounds are 3.22 and 3.68 meV. The stronger bound than 371 uses a fixed mass and the additional ee constraint. It does not cover all masses between 3 and 5 meV, a larger oscillation-parameter region, or textures outside the specified phase deformation. It does not claim optimality of the bounds.

Reproduce with `python experiments/2026-12-11-iter372/circle_cover.py`. [Full output](../../experiments/2026-12-11-iter372/output-circle.txt).
