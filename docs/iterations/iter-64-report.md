# Iteration 64 report (2026-12-06)

Plan: [`iter-64.md`](iter-64.md). Output: `experiments/2026-12-06-iter64/output-iter64.txt`. Probe 108. Corpus: the 100 Feynman formulas, name-based dictionary (entries of at least 4 nodes), 60 relabelled nulls per step.

| step | formulas left | bits saved | null mean, 97.5th percentile |
|---|---:|---:|---|
| 0: all | 100 | 826 | 5, 34 |
| 1: remove the 6 formulas containing the Lorentz factor with `v` | 94 | 460 | 6, 13 |
| 2: also the 3 with the Planck factor | 91 | 242 | 7, 15 |
| 3: also the 2 with the Lorentz factor with `u` | 89 | 186 | 8, 15 |
| 4: also the Doppler factor `1/(1 - v/c)` | 87 | 142 | 8, 23 |
| 5: also the magnetic Boltzmann argument | 85 | 105 | 10, 33 |
| 6: also the depolarisation factor | 83 | 74 | 9, 17 |

Gate (after removing the three largest families, still above the null's 97.5th percentile): **met** (186 against 15, and still above at every later step).

## Reading

- The saving is concentrated, not carried by one family only: removing the 6 formulas with the Lorentz factor costs 44% of the bits (826 to 460); removing the 11 formulas of the three largest families leaves 186 bits (23%); after 17 formulas are removed the remaining 83 still save 74 bits against a null of at most 17.
- So the shared structure is a gradient: a handful of formulas (special relativity, the Planck factor) hold most of it, a long tail of smaller pieces holds the rest. That agrees with what a physicist would expect from a text with a chapter on relativity and one on thermal radiation, and says that F005 is not an artefact of one family.
- Read together with iteration 53 (no name-level transfer to other books), these are the pieces of **one author's set of topics**; the claim "laws are built from shared pieces" is supported within the set with a gradient of importance and not demonstrated across sources.

## Next

```mermaid
graph TD
  I64([iter 64: shared structure is concentrated but not one family]) --> I65[65 owner graph and final summary]
  I64 --> I66[66 layer 3b needs data: a corpus of Lagrangians and their equations of motion]
```
