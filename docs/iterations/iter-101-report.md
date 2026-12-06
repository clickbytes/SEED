# Iteration 101 report (2026-12-06)

Plan: [`iter-101.md`](iter-101.md). Output: `experiments/2026-12-06-iter101/output-iter101.txt`. Probe 136. Dimensions: the authors' `units.csv` (third-party copy), not my assignments.

## Result

| corpus | reading | real unit-fixed share | vocabulary null mean [2.5%, 97.5%] | real minus null |
|---|---|---|---|---|
| 100 Feynman | (a) as given | 26.0% | 47.6% [38.5, 57.1] | -21.6 points |
| 100 Feynman | (b) constants set to 1 | 26.0% | 47.6% [38.5, 57.1] | -21.6 points |
| 120 with the 20 bonus formulas | (a) | 22.5% | 44.4% [35.8, 53.3] | -21.9 points |
| 120 with the 20 bonus formulas | (b) | 22.5% | 44.4% [35.8, 53.3] | -21.9 points |

Gate (below the null's 2.5th percentile, or at least 5 points below the null mean): met in all four rows. The real share, 26.0%, is the same as in iteration 46 with my dimensions, so the 19 disagreements of iteration 98 do not touch the count of one-group laws. The null mean is higher than in iteration 46 (47.6% against 40%) because the authors' dimensions are finer in places (lengths, intensities), which makes random sets less degenerate; the gap to the real share grows from 14 to 22 points.

## Notes

- Readings (a) and (b) are numerically identical here: setting constants to 1 changes k in none of the 100 laws and, with the same seed, in none of the null draws. So (b) is not an independent check in this run; it is shown because it was registered.
- The same-corpus caveat holds: the bonus formulas come from the same dataset release.

## Conclusion

The withdrawal of F001 does not depend on my dimension assignments: with the authors' dimensions, Feynman laws are less unit-fixed than random sets of the same quantities. F001 stays withdrawn; nothing in `findings/` is promoted by this.

## Not done: F005

F005 works on expression trees and variable names; the authors' dimensions enter it only in the optional dimension-typed variant, which was not part of the finding. I did not rerun it and do not claim a check of F005 from this iteration.
