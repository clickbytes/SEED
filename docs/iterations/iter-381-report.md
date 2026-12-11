# Iteration 381 / Probe 420 — phase-gap certificate

Status: complete

The `(+,+)` sign pair cannot match both classes at common `|Mee|=3 meV` in the continuous phase gap `[255.1°,256.25°]` under the original 314 angle, ratio and reactor gates, zero lightest mass, both atmospheric scalar windows, and the JUNO solar scalar window. The two atmospheric ranges are applied by intersection `[.002454,.002576] eV²`; the solar interval is `[.0000738,.0000762] eV²`. This is a necessary-condition calculation, not joint-fit likelihood evidence.

The proof restarts on the full original angular rectangle and reduces the dimensions to the ratio and `|Uτ3|²`. Interval trigonometry covers the full phase gap, and reactor uncertainty is retained throughout. Both possible electron phase directions are kept until ruled out. The linked splittings satisfy `Δm²21 = r Δm²3ℓ`; the algorithm first intersects the atmospheric scale with the solar scale divided by the ratio and then bounds the squared normalized mass divided by that same ratio. The cover closed in 9,345 boxes with zero unresolved. Leaves were cut by incompatible tau phase direction (3,640), solar splitting (753), common normalized mass (268) or solar angle (12).

The independent numerical diagnostic found 550 crossings, of which 10 satisfied both atmospheric windows. Its best `Δm²21` within those windows was `7.1582535894e−5 eV²`, still `2.217464106e−6 eV²` below the solar floor. The masses replayed independently as `3.000000000000001` and `3.0 meV`. The numerical scan is not used as proof. Combined with 367 (narrow, weaker solar requirement) and 355 (wide, same scalar requirements), this closes the `(+,+)` branch on `[254.9°,257.5°]` under the shared assumptions. No other sign pairs were tested in this gap.

Reproduce with `python experiments/2026-12-11-iter381/phase_gap.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter381/output-phase-gap.json).
