# Iteration 107 report (2026-12-07)

Plan: [`iter-107.md`](iter-107.md). Code: `experiments/2026-12-07-iter107/` (`meter_gpu.cu`, `build.bat`, `gpumeter.py`, `validate107.py`, `run107.py`, `chance107.py`, `precise107.py`, `decode107.py`); outputs `output-k5.txt`, `output-k6.txt`, `output-chance.txt`, `output-precise.txt`, `output-decode.txt`. Probe 142. Hardware: RTX 3070 Ti (8 GB), CUDA 13.4, double precision.

## G1: the GPU meter reproduces the CPU meter (met)

On the 50 targets of iteration 10 (22 precise ratios and 28 pairwise relations; integer-matched nulls; 4,000 nulls each), sizes 1 to 4: the largest difference in best relative error is 2.5e-16 (gate 2e-11), and every p-value and corrected p is identical (gate 0.01). No mismatches. The GPU version also gives the same `p` as `calibrate` because `calibrate`'s null generation was factored into `meter.make_nulls` without changing behaviour (the 100 existing tests still pass).

Timing: 4 leaves, CPU 3.8 s against GPU 0.3 s. 5 leaves: GPU 1.3 s for 50 targets. 6 leaves: GPU 51 s for 50 targets (level 5 holds 25.5 million distinct values; the CPU version stores a Python string per value and was not attempted at 6 leaves). 7 leaves is out of reach: level 6 alone is billions of values and does not fit in 8 GB.

## G2: do longer formulas match the constants? No more than chance (met as stated)

Rule written before the run: a target counts as matched if a formula of at most K leaves lies within 3 sigma of its measured value and the corrected p is below 0.01; the count is evidence only if it exceeds the chance expectation by more than two standard deviations. The chance expectation comes from 200 random targets of the same value range (log-uniform 1.2 to 5000), counted the same way at each precision.

| leaves | targets within 3 sigma (of 50) | chance expectation | targets with u <= 1e-9 (22): within 3 sigma | chance expectation |
|---|---|---|---|---|
| 4 | 0 (iteration 10) | 0.6 | 0 | n/a |
| 5 | 11 | 12.5 | 0 | 0.09 |
| 6 | 31 | 28.2 | 4 | 2.23 ± 1.37 |

- **At 5 leaves** nothing precise is matched: of the 22 ratios known to 1e-9 or better, none has a formula within 3 sigma (chance expects 0.09). The 11 matches are all in targets with relative uncertainty 2e-8 or larger, where chance matches are expected (12.5).
- **At 6 leaves** the count (31 against 28.2) is not above chance. The four matches among the precise targets are 1.3 standard deviations above the chance expectation, below the registered threshold of 2.
- **The six targets known to 1.5e-10 or better** (the deuteron, alpha-particle, helion, triton and electron mass ratios to the proton, and the fine-structure constant) are the decisive ones: no formula of 5 or 6 leaves lies within 3 sigma (nearest at 6 leaves: 25 sigma; chance expectation 0.04).
- **One target passes the corrected-p rule at 6 leaves**: (mu_p/mu_N)^2 = 7.799996290, corrected p = 0.003, 0.09 sigma. Among 50 targets about 0.5 such p-values are expected by chance, and a correction for 50 targets gives 0.15. The formula found, 8 - 2^((2/9)^7)/5 = 7.799996290, is 7.8 (which is 8 - 1/5) with a tiny tuned term subtracted: the textbook look of an overfit. Not a candidate.
- The other three precise 6-leaf matches (decoded where possible): 1/alpha divided by mu_p/mu_N = 49.06677031 = (6 + 6^(e/4^5))^2 (0.28 sigma, corrected p 0.063; same tuned-small-term look); two more at 2.1 and 2.5 sigma with corrected p of 0.80 and 0.43, formulas not recovered by the decoder (stated, not investigated).

## G3: power

Fraction of random targets with a formula of at most K leaves within 3 sigma by chance:

| relative precision u | 4 leaves | 5 leaves | 6 leaves |
|---|---|---|---|
| 1e-6 | 0.18 | 1.00 | 1.00 |
| 1e-8 | 0.00 | 0.12 | 0.98 |
| 1e-10 | 0.00 | 0.00 | 0.04 |
| 1e-11 | 0.00 | 0.00 | 0.01 |

So a match is informative only if the target is known to about 1e-10 or better at 6 leaves, 1e-8 at 5 leaves, 1e-5 at 4 leaves. Each extra leaf costs about two orders of magnitude of precision. This is the quantitative form of the earlier statement that longer formulas "would need more precision than exists".

## What changes in F003

The negative extends from 4 to 5 leaves for the 22 ratios known to 1e-9 or better, and from 4 to 6 leaves for the six ratios known to 1.5e-10 or better. For the less precise constants and for 6 leaves in general, the statement stays "could not have been found". The computation that made this possible is the GPU enumeration; the physics did not change.
