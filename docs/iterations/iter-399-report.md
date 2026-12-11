# Iteration 399 · onset of midpoint phase feasibility

Status: complete

The shorter-arc midpoint reduces the largest inherited phase displacement to half the angular separation of the two archived phases (83.44401° and 84.62637°). At that common phase, the ee circle first touches 3 meV at m1=1.17234961 meV for the 255° anchor and 1.24711473 meV for the 257.5° anchor. Both mass matrices replay directly at contact within 4.8×10⁻¹³ meV after row rephasing.

The derivative bound for the massive-column resultant magnitude is at most 0.158 per meV on [0,5]. The radius of the light contribution grows at least 0.668 per meV. Thus the difference decreases strictly, while the sum grows strictly. Endpoint checks of both circle inequalities establish that the shorter-arc midpoint is feasible from the corresponding first contact through 5 meV and cannot be feasible below it. This establishes onset of the minimal angular displacement for full matrix equality in the restricted rank-three extension. It does not exclude full equality with larger phase displacements below the midpoint threshold, and it is not a result of the original SEED texture.

Reproduce with `python experiments/2026-12-11-iter399/midpoint_onset.py`. [Full output](../../experiments/2026-12-11-iter399/output-midpoint.txt).
