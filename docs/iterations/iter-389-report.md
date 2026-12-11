# Iteration 389 · robust near-zero ee conditioning at 57°

Status: complete

The outward phase-conditioned enclosure covers the entire common lightest mass interval [0,5] meV for inherited displacements up to 57° at both fixed anchors. The lower gaps are 0.11941 meV at 255° and 0.40682 meV at 257.5°, rounded downward. No tile remains unresolved. The minimum-bound mass tiles are 4.15625–4.1875 meV and 3.9375–3.96875 meV respectively. These locations describe the weakest interval bounds, not locations of physically minimized gaps.

The necessary ee triangle test allows the cover to include the first tile containing zero, where a first-column phase expression divides by a magnitude interval containing zero. In that case the eμ reverse triangle interval is retained, preserving soundness. In all other tiles both circle solutions are enclosed and intersected with the phase-free eμ enclosure. The scope remains the same fixed coefficient boxes and mixing anchors as 372, and a common ee magnitude of 3 meV.

Reproduce with `python experiments/2026-12-11-iter389/conditioned.py`. [Full output](../../experiments/2026-12-11-iter389/output-conditioned.txt).
