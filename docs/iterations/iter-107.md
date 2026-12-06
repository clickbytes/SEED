# Iteration 107 plan (2026-12-07): CUDA numerology meter; F003 beyond four leaves

Owner's request: a CUDA simulation of this model's computations. The one computation whose size limits a scientific statement is the numerology meter: F003 says "no formula of up to 4 leaves matches a precise CODATA ratio", and longer formulas were never excluded because enumeration on the CPU stops at 4 leaves. The other computations (permutation nulls, the renormalisation-group Monte Carlo of iteration 104) already run in seconds on the CPU, so they are not ported.

Hardware found: NVIDIA RTX 3070 Ti (8 GB), CUDA 13.4, MSVC 2022. All arithmetic in double precision (targets are known to 1e-11 relative).

## Method

`experiments/2026-12-07-iter107/meter_gpu.cu` enumerates every expression over the same alphabet and operators as `src/seed/meter.py` (leaves 1..9, pi, e; +, *, -, /, ^ with the same range and power rules), stores levels 1..K-1 sorted and de-duplicated on the device, generates level K on the fly inside each target's window, and for the target and each null number returns the nearest relative error per level. Python recombines the levels into the same p-values as `calibrate` (same null numbers: the null generation of `calibrate` is first factored into `meter.make_nulls`, behaviour unchanged).

## Gates (written before any 5- or 6-leaf number is seen)

- **G1, equivalence at 4 leaves.** For the 22 precise ratios and 28 pairwise products of iteration 10 (50 targets, integer-matched nulls, 4000 nulls): GPU against CPU, per target and size 1..4, best relative error equal within 2e-11 (the de-duplication tolerance), and p-values within 0.01. If this fails, nothing from 5 or 6 leaves is reported as a result.
- **G2, no match at 5 and 6 leaves.** A target counts as matched only if some formula of at most K leaves lies within 3 sigma of the measured value **and** the corrected p is below 0.01 (stricter than 0.05 because the grammar is much larger). Chance expectation: the number of 3-sigma matches among the 50 targets expected by chance is estimated from 200 random targets of the same value range and the same precision as each real target (matches counted the same way); the real count counts as evidence only if it exceeds that expectation by more than two standard deviations.
- **G3, power statement.** For K = 5 and 6: the fraction of random targets with a 3-sigma match by chance, at relative precision 1e-6, 1e-8, 1e-10, 1e-11. This says up to which precision a longer formula could still be told from chance.
- K = 7 is out of scope: level 6 alone is billions of values and does not fit in 8 GB; stated now.
