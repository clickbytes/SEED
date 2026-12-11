# Iteration 407 / Probe 446 — endpoint envelope closes the equal-direction remainder

Status: complete

The entire `(+,+)` equal-direction remainder from 400 is excluded on `[257.5°,259.3°]` under the original 314 physical gates, exactly zero lightest mass, common `|Mee|=3 meV`, both atmospheric scalar windows, and the JUNO solar window. Together with 400's conjugate-direction proof, this closes both directions continuously. With the earlier lower-phase certificates, the same-sign `(+,+)` exclusion now reaches continuously from `254.9°` through `259.3°` under these assumptions.

The run reads all 78,596 saved 400 residual boxes and restarts on their conservative outward projection. Interval Newton contracts tau probability separately for each ratio interval. At every ratio box, the allowed normalized mass maximum derives from the decimal-directed common scale intersection `DMA ∩ (DMS/r)`. For a lower bound on the model mass, the reactor or phase interval is replaced by the corresponding extremal endpoint only after an interval derivative proves monotonicity on the full relevant box. Unproven monotonicity keeps the whole interval. This does not infer a derivative sign from sampled points.

All 2,993 visits closed with zero unresolved. The terminal cuts were normalized mass above the allowed maximum (1,189), empty interval Newton intersection (287) and tau-direction incompatibility (21). The smallest mass rejection margin across mass-cut leaves was `1.55290334e−6 meV`, a proof margin rather than a physical minimum. Combined with the independently replayed feasible point at `259.3468090223°` from 398, the earliest compatible phase above `257.5°` is bracketed between `259.3°` (excluded) and `259.3468090223°` (numerically demonstrated). No conclusions about charged/quark completion are made.

Reproduce with `python experiments/2026-12-11-iter407/endpoint_envelope.py` (NumPy and SciPy, plus the 400 compressed residual). [Full output](../../experiments/2026-12-11-iter407/output-envelope.json).
