# Iteration 22 report (2026-12-06)

Plan: [`iter-22.md`](iter-22.md). Output: `experiments/2026-12-06-iter22/output-iter22.txt`. Probes 069-070.

| Node | Result | Gate |
|---|---|---|
| 22J1 leave-one-out, Moseley | all 19 refits give s = 0.31, p = 2.07 (grid step 0.01); rms 0.014% to 0.020% | **stable**: no single recalled value drives the result |
| 22J2 Kepler profile | sharp minimum at p = 1.50 (s = 0); rms 0.056% = 1.2 x rounding noise; p = 1.48 or 1.52 is 30 to 63 x noise | **pass** |

## Reading

- The profile method is validated on a known law: for Kepler it returns the exact exponent with the residual at the rounding level, and nothing else on the grid comes close. That is the calibration for reading the Moseley profile of iteration 21, where the textbook pair is 23.6 x noise while the best pair is 3.2 x noise.
- Leave-one-out does **not** show the Moseley result is right; it shows it is not caused by one bad entry. A systematic error in the recalled values (all too high or too low by a constant, a different tabulated line, Kalpha1 against the weighted Kalpha) would survive it. The K-alpha energies remain unsourced; no primary table was reachable in this session.
- The Moseley estimate (p = 2.07, s = 0.31) is what *these* numbers say. The physical reading requires screening plus relativistic and the Kalpha1/Kalpha2 split, which is outside what has been checked.

## Wrap-up of this session's run of iterations (1-22)

- Stable, checked results: units fix most of physics; instrument limits and recall curves; Kepler and Balmer recovered; filling operators with their limits; no numerology on CODATA ratios; the numbers in laws are mostly 1, 1/2 and pi multiples with pi mostly from geometry.
- Open and flagged: Moseley parameters (unsourced data), quark Koide (old, mixed-scheme data), ionisation-sign rule beyond Z = 54, nuclei.

## Next

```mermaid
graph TD
  I22([iter 22 done]) --> K1[23K1 sourced K-alpha and K-beta tables, rerun profile with Ka1 and Ka2 separately]
  I22 --> K2[23K2 ionisation rule for Z = 55..86: add the 5d/4f competition and frozen-test on actinides 87..103]
  I22 --> K3[23K3 operator corpus D11: first operator Maxwell/Poisson with a failing baseline]
  I22 --> K4[23K4 owner review: three decisions, name change, public or private]
  K1 --> R23[iteration 23 report, PR]
  K2 --> R23
  K3 --> R23
  K4 --> R23
```
