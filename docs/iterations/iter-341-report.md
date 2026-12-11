# Iteration 341 · reduced representations of the phase branch

Status: complete

On the five reserved 338 samples, the maximum absolute mass residual is 0.002273 meV with an endpoint line, 0.0001112 meV with piecewise linear interpolation and 0.000007534 meV with a shape-preserving cubic. These approximations interpolate two angle coordinates, then reconstruct both effective masses. None substitutes for checking the original charged gates at a new point.

The local reactor slope falls from 0.00108150 to 0.00056411 in sin²θ13 per degree between the first and last of the eleven sampled phases. The atmospheric slope is positive at all samples. Halving finite-difference steps changes either coordinate slope by at most 2.8×10⁻¹¹. The sampled kinematic Jacobian determinants range from −183.65 to −124.58 in the recorded coordinates and units. These are local numerical controls and neither certify continuous invertibility nor predict a new physical quantity.

Reproduce with `python experiments/2026-12-11-iter341/branch_shape.py`. [Full output](../../experiments/2026-12-11-iter341/output-shape.txt).
