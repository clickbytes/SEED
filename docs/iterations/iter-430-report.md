# Iteration 430 / Probe 469 — opposite interference on the original angular gates

Status: complete

The 427 sign result extends to the original 314 angular gates for the intrinsic `(+,-)` pair. On `s12²∈[.2954,.3222]`, `s23²∈[.438,.502]`, `s13²∈[.02134,.02362]`, `r∈[.029,.0308]`, and `δ∈[254.9°,259.3°]`, the rank-two texture with exactly zero lightest mass has strictly positive `Im[(Ue2 Ue3*)²]` for class 102 and strictly negative for class 120, in the aligned phase convention. These are angular gate limits, not the narrower reactor grid used by some earlier searches.

The directed interval cover succeeds on the full relaxed rectangle, even treating the solar angle as independent and without E17 contractions. It visited 31,359 boxes, all 15,680 leaves established both signs, and none remain unresolved. Conservative dimensionless bounds rounded toward zero are `ImE102 ≥ .0002478175` and `−ImE120 ≥ .0042452533`. The accompanying 4,055 physical E17 numerical Takagi comparisons all agree. They are controls, not the proof.

This extends only the sign premise. The numerical 425/426 contrast bounds remain statements about their own input rectangle. Branch exclusivity, common-mass matching, and full charged/quark completion are not inferred for this widened domain.

Reproduce with `python experiments/2026-12-11-iter430/wide_interference.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter430/output-wide-interference.json).
