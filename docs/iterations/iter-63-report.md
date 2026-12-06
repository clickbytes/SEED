# Iteration 63 report (2026-12-06): consolidation

Documentation only: `summary.md` (item 1 corrected to match the withdrawal of F001; items 13-16 added for iterations 47-62; the closing paragraph counts five retractions or narrowings), `owner-checkpoint.md` (section for iterations 42-63 and a decision about a second independent source), `CHANGELOG.md` (v0.7). Tag `v0.7` after the merge.

```mermaid
graph TD
  I63([iter 63, v0.7]) --> D{owner: second independent source of formulas}
  D -- file or list provided --> R[repeat F005 and F006 on it with the registered nulls]
  I63 --> L3[layer 3b: symmetry and equations of motion; needs a corpus of differential equations or Lagrangians first]
  L3 --> C[family corpus extended: Lagrangians with their Euler-Lagrange equations and symmetries, then the finder's analogue: which symmetries leave which formulas invariant]
  R --> E{anything survives a second source}
  C --> E
  E -- yes --> W[write up: known principles pay for X bits of the corpus, remainder Y]
  E -- no --> N[narrow or withdraw F005 and F006]
```
