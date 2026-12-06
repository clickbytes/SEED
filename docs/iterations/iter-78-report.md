# Iteration 78 report (2026-12-06)

Plan: [`iter-78.md`](iter-78.md). Output: `experiments/2026-12-06-iter78/output-iter78.txt`. Probe 118.

| reading | real cyclic coordinates (multi-coordinate systems) | null mean, 95% interval | above 97.5th |
|---|---:|---|---|
| (a) registered | 8 of 15 | 8.0 [6, 10] | no |
| (b) only coordinates whose velocity still appears (post hoc) | 8 | 6.0 [4, 9] | no |

Gate: **not met** in either reading.

## Reading

- Reading (a) has a flaw found in the output: when the redraw removes a coordinate from the Lagrangian altogether, that coordinate counts as cyclic, which makes the null as high as the real count. Reading (b) removes that and the null falls to 6.0, still not below the real 8.
- The result says: with 5 multi-coordinate systems of 2 or 3 coordinates, the number of cyclic coordinates in the hand-written Lagrangians cannot be told from redrawn ones. The corpus is too small (15 coordinates) and written with the answer in view; the redraw also keeps the potentials' structure, so cyclic coordinates arise often anyway. No claim that physical systems have more conserved momenta than chance; the symmetry instrument remains a checked tool and nothing more.

## Next

```mermaid
graph TD
  I78([iter 78: conserved-momenta count not above redraw null; corpus too small]) --> I79[79 stop the hand-written Lagrangian line until an external corpus exists]
  I79 --> I80[80 owner summary and decision on the second independent source]
```
