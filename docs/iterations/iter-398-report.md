# Iteration 398 / Probe 437 — numerical upper bound on same-sign onset

Status: complete

A checked `(+,+)` point already reaches both atmospheric scalar windows and the JUNO solar window at `δ=259.3468090223°`, well below the previous exhibited `260.15°` interior phase. The recipe uses `r=.03007334881526696`, `s13²=.02135`, `s23²=.47845650273957`, and `s12²=.30619871122545`. The linked atmospheric and solar splittings are `.0024540001000000 eV²` and `.0000738000010000 eV²`. Independent normalized Takagi evaluation gives `2.9999999999999996` and `2.9999999999999987 meV` at the chosen scale.

The reduced equal-tau-direction root was solved in `t=|Uτ3|²∈[.49,.53]` for each ratio. SLSQP optimized the common mass on that branch from four fixed seeds with zero and positive scalar margin. The unpadded optimizer approached `δ≈259.346807028°` at the lower endpoints of both splitting windows and the original reactor floor. The reported upper bound uses the deliberately padded threshold, which was replayed against the original physical angular gates. The point lies on the reactor boundary but has positive margins from both scalar lower limits, approximately `1e−10` and `1e−12 eV²` respectively.

This exhibits a numerical upper bound on the earliest admissible phase, not proof of the onset or evidence against other roots in `(257.5°,259.3468090223°)`. Earlier exclusion through `257.5°` is unchanged. No charged/quark completion is claimed here.

Reproduce with `python experiments/2026-12-11-iter398/onset.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter398/output-onset.json).
