# Iteration 50 report (2026-12-06): consolidation

No new hypothesis. Output: `experiments/2026-12-06-iter50/output-iter50.txt` (probe 096).

- **F005 added** to `findings/` (laws of the independent corpus compress by 11 shared pieces; survives de-duplication).
- **F002 downgraded** after the recount on the independent corpus: all 373 numeric atoms are small integers (73.5%), simple rationals (17.7%) or pi (8.8%); 22 distinct values. True, and true of any textbook formula; no null separates it from a trivial reading.
- **F001 withdrawn** (iteration 46) and **F004** stands.
- Status of the single line of work (`docs/critical-review.md` section 6): layer 1 (units) done on an independent corpus, with the surprise that textbook laws are *less* unit-fixed than random combinations of quantities; sub-structure measured as a dictionary in bits, with nulls and de-duplication; derivation graph approximated by template and subsumption; layers 2 (symmetry) and 3 (equations of motion) not started.

```mermaid
graph TD
  I50([iter 50: findings F001 withdrawn, F002 downgraded, F005 added]) --> I51[51 name-invariant dictionary: match pieces up to renaming of a quantity]
  I51 --> I52[52 second independent corpus: different source, same pipeline, same gates]
  I52 --> I53[53 layer 2: invariances as operators on the formulas: scaling, rotation, exchange; which pieces they generate]
  I53 --> I54[54 definition note: structure as bits, layers and nulls in one page]
```
