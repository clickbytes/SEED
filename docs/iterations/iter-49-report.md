# Iteration 49 report (2026-12-06)

Plan: [`iter-49.md`](iter-49.md) (reductions and gate written before the run). Output: `experiments/2026-12-06-iter49/output-iter49.txt`. Probe 095.

| set | formulas | tokens | entries | bits saved | null mean, 95% interval |
|---|---:|---:|---:|---:|---|
| all | 100 | 1,257 | 11 | 826 (9.3%) | 4 [1, 18] |
| (A) one representative per template class | 75 | 1,005 | 10 | 472 (6.8%) | 7 [5, 13] |
| (B) A without subsumed formulas | 74 | 987 | 10 | 355 (5.2%) | 8 [6, 16] |

Gate (above the null's 97.5th percentile in A and B): **met**. The z-scores in the output (+105 to +269) come from a very narrow null and should not be quoted; the absolute gap is the result: 355 bits against a null of 8.

## Reading

- Removing exact duplicates of shape (25 of the 100 formulas share a template with an earlier one) and formulas that contain nothing of their own (one more) cuts the saving from 826 to 355 bits but leaves it far above the null. So the sharing is **not only duplication**: 74 formulas still compress by 5%, mostly through the Planck/Bose factor (twice), the Lorentz factor (twice, once under another velocity symbol), and the magnetic Boltzmann argument.
- About 57% of the original saving (826 to 355) was duplication-like; the rest is shared named structure among formulas that differ in shape.
- The dictionary does not identify the Lorentz factor written with `v` and with `u` as one piece, since it matches variable names; a name-invariant dictionary (match up to renaming of a quantity) would find more sharing. Left for later.
- The "independent laws" count remains a proxy: 74 to 75 of 100 formulas are template-independent; whether they are physically independent (derivable from one another) is a judgement this iteration deliberately did not make.

## Next

```mermaid
graph TD
  I49([iter 49: sharing is not only duplication]) --> I50[50 consolidation: findings F005 (sub-structure), F001 withdrawn recorded, README graph]
  I50 --> I51[51 layer 2: name-invariant dictionary and symmetry: does matching up to renaming of a quantity add more?]
```
