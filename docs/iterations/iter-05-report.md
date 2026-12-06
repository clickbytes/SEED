# Iteration 5 report (2026-12-06)

Plan: [`iter-05.md`](iter-05.md). Output: `experiments/2026-12-06-iter5/output-iter5*.txt`. Probes 039-040.

| Node | Result | Gate |
|---|---|---|
| 5R1 ionisation drops | filling operator (no parameters) predicts the direction of change of the first ionisation energy for Z -> Z+1 correctly in 26 of 35 steps (74%); finds 9 of 12 real drops, 6 false drops. Random baseline at the same rate: mean 52%, 95th percentile 66% | **fail** (needed 85%), but well above chance |
| 5R1 post hoc | if pairing in an s subshell does not count as a drop: 30/35 (86%) | post hoc, chosen after seeing the errors, **not a test** |
| 5R2 Woods-Saxon, 3 parameters | 189 points over (r0, a, C): no exact set; best {2, 8, 20, 50, 82, 126} at (1.27, 0.70, 34): 28 still missing | **fail** |

## Reading

- The filling operator carries real predictive content for a quantity it was not designed for (74% against 52% by chance): drops at p-subshell starts and at N->O, P->S, As->Se. The pre-registered rule over-predicted: it counted the pairing in an s subshell as a drop (H->He, Li->Be, Na->Mg, K->Ca all rise), and it misses d-block irregularities (Ti->V, Fe->Co, Co->Ni drops; Ca->Sc and Mn->Fe false). The d block is where the one-electron picture is known to fail; the operator inherits that.
- The post hoc 86% shows how fast an after-the-fact rule reaches the gate. It is recorded only so nobody mistakes it for confirmation. A fair test needs a rule frozen before the data, on different atoms (Z = 37-54), which needs data entry from a verified source first.
- The 28 stays missing in a Woods-Saxon family with three scanned parameters. Six of seven is the best result across five runs in different families; the missing number is always 28 (the 1f7/2 closure). Why is not established here; 6S4 will test one candidate (surface spin-orbit shift) and count its parameters. `output-iter5.txt` is the first full run; `output-iter5-r1.txt` repeats 5R1 with the post hoc variant added.
- Data caveat: the ionisation energies were entered from memory (to about 0.01 eV) and are **not yet checked against NIST**. The directions of change used here are far larger than any plausible error, but the source must be attached before this probe is cited.

## Next

```mermaid
graph TD
  I5([iter 5 done]) --> S1[6S1 fetch NIST first ionisation energies Z = 1..86 with source, replace memory values]
  I5 --> S2[6S2 frozen rule on Z = 37..54: pairing only for g > 1, no retuning]
  I5 --> S3[6S3 second ionisation energies: the same operator on a different observable]
  I5 --> S4[6S4 nuclear 28: add surface spin-orbit shift, count parameters honestly]
  S1 --> S2
  S2 --> G{>= 85% held-out, above baseline}
  S3 --> R6[iteration 6 report, PR]
  S4 --> R6
  G --> R6
```
