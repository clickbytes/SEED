# Iteration 70 report (2026-12-06)

Plan: [`iter-70.md`](iter-70.md). Corpus: 12 hand-written Lagrangians (`experiments/2026-12-06-iter70/iter70.py`). Output: `output-iter70.txt`. Probe 112.

| measure | result | target |
|---|---|---|
| recall of the written conserved quantities | 20 of 20 (100%) | at least 90%: met |
| unexpected reports | 0 | |
| controls: symmetry broken by an added term but still reported | 0 of 20 | at most 10%: met |

## Errors recorded

1. First run: recall 9 of 20 (45%). Cause: the time-translation test differentiated the Lagrangian through the functions q(t) and q'(t), so it saw implicit time dependence and reported no energy conservation anywhere. Fixed by replacing q(t) and q'(t) by plain symbols before taking the explicit derivative with respect to t; the targets were not changed.
2. The plan text listed the projectile's conserved set as "p_x, p_z, E"; the code (written from the physics) has p_x, p_y, E (z carries the gravity). The plan text was a typo; the code was run as written and the result agrees with it.

## Reading

- The instrument works: cyclic coordinates and explicit time independence are found with no false positives, on a corpus written with the answer in view. It finds Noether's two simplest cases only (translation of a coordinate, translation in time); rotations and boosts of the coordinates (angular momentum in Cartesian coordinates, for example) are not covered and would need the full symmetry-generator test.
- It gives layer 3b its first instrument; what it has not done is run on anything not written by me. The data problem (a Lagrangian corpus not written by me) is the next piece.

## Next

```mermaid
graph TD
  I70([iter 70: Noether finder, recall 20/20, controls 0/20]) --> I71[71 general generators: rotations of the coordinates in Cartesian form, with controls]
  I71 --> I72[72 a symmetry-compression measure: how many bits of the 12 equations of motion the symmetries save]
```
