# Iteration 142 report (2026-12-07): seed families SEED-01 and SEED-02 on nine fermion masses

Plan: [`iter-142.md`](iter-142.md), committed before the recorded run. Script and output: `experiments/2026-12-07-iter142/seedfam142.py`, `output-seedfam142.txt`. Probe 182 (provisional). Data: the nine masses of `data/pdg-2024/values.md`, read from the PDG 2024 summary tables on 2026-12-07.

## Result

- Best fit of one seed with integer charges: s = 1.294 (ε = e^-s = 0.274), Q = 0.159 (random masses have RMS 0.289); charges spread over 10 steps, about 18 bits of integers.
- **S-G0 (planted control) met**: 20 of 20 planted sets recovered.
- **S-G1 (null, 5,000 sets with the span fixed): not met.** The null mean of Q is 0.161; 2,170 of 5,000 null sets fit as well or better; p = 0.434.

## Reading (fixed in the plan)

p ≥ 0.01: **SEED-01 and SEED-02 are not supported on these inputs.** With nine masses spread over about 12 e-folds and a seed allowed to range from 1.2 to 3.0, an integer-charge family fits random masses as well as the real ones; the integers are free choices that cost about 18 bits. This matches the closed branch X.2 of the plan tree and the result of F003; it does not use any information the earlier iterations lacked.

## Limits

Mixed schemes (pole, MS-bar at 2 GeV, MS-bar at the mass); masses at low scales; the null fixes the span only; one family written two ways; no hold-out. Not tested here: families with several parameters, or with integers fixed by a symmetry (the Froggatt-Nielsen charges of the owner's earlier work in another folder, which is not in this repository).
