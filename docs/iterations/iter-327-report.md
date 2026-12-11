# Iteration 327 · independent released-phase replay

Status: complete

Every passing trial of 325 was reconstructed from physical coordinates without running the optimizer. All 24 trials at four phases reproduce both fixed splittings 0.002514 and 0.0000750 eV² and pass the forward gate, physical bounds, angle targets and CP orientation. The greatest deviation from |M_ee|=3 meV is 3.80×10⁻¹³ meV. The recorded atmospheric measurements admit the fixed splitting in both one-error scalar intervals. This is independent numerical replay, not an independent experiment.

Reproduce with `python experiments/2026-12-11-iter327/replay.py`. [Full output](../../experiments/2026-12-11-iter327/output-independent.txt).
