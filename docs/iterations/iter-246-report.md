# Iteration 246 · tangent sensitivity of the central 120 branch

Status: complete

At both central-angle 120 controls the four-angle Jacobian on the fixed-ratio face has effective rank three, as expected from the E17 relation. The three large singular values are about 10440–10460, 3780–3810 and 1790–1795 in the selected normalized units. The fourth falls from about 1.9×10⁻⁶ at step 10⁻⁴ to 2.0×10⁻⁷ at 10⁻⁵. Varying η alone produces a nonzero mass derivative, about ∓0.02930 meV per degree for the two controls, and a phase derivative of about ±1.0689 degrees per degree. Compensating the variation to preserve the angles reduces the mass derivative magnitude to below 8×10⁻¹⁰ meV per degree and the folded-phase derivative to below 2.4×10⁻⁸ degrees per degree in both finite-difference calculations.

At η = ±0.01° and ±0.05°, all eight independently reconstructed finite controls obey the angle tolerances, gate and original mixing and splitting-ratio caps. Across the controls the mass changes by less than 5.5×10⁻¹² meV and the relative phase by less than 2.1×10⁻¹⁰ degrees. Thus η is numerically absorbed by the available mixing changes along the tested directions at the ratio cap. A compensated inward shift in the splitting ratio lowers the mass at about 0.05920 meV per full unit interval (ratio change 0.0018), in both controls. The tangent estimates and eight finite checks describe local flatness along the tested face and leave distant branches open.

Reproduce with `python experiments/2026-12-11-iter246/sensitivity.py`. [Full output](../../experiments/2026-12-11-iter246/output-sensitivity.txt).
