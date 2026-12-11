# Iteration 225 Q — preregistered local plan

## Question and scope

Test whether other nondegenerate normalized Clebsch classes can meet the fixed
120-alignment target already reached in iteration 219. Targets and tolerances
are fixed before scoring:

- \(\delta_\ell=105.0^\circ\), tolerance \(0.1^\circ\)
- \(m_{ee}=3.000\,\mathrm{meV}\), tolerance \(0.001\,\mathrm{meV}\)
- \(\sin^2\theta_{23}=0.447\), tolerance \(0.0001\)
- original iter206 joint gate \(\leq1\), exact zero matching mismatch

Use the 27 nondegenerate normalized classes, four CKM sign pairs, positive
mirror, the sole surviving root from iterations 210–220, and alignment 120.
The operator \((3,9/2,1/6)\) is a positive control only: agent `majorana` is
working that operator in iter224, so this iteration will not refine its points.
The two \(c_x=c_y\) classes remain excluded by the Q trace enclosure.

## Coverage pass

Use common random numbers with seed 22501: 1,024 global unit points plus
1,024 local points jittered by width 0.10 around the six best valid iter206
Q-conditioned witnesses, cycled by index. Score all 108 class/sign strata
(27 classes × 4 sign pairs) at alignment 120, positive mirror, surviving
root. The objective is the maximum absolute target-scaled residual when the
original gate passes; otherwise rank by a penalty above all feasible points.

Re-evaluate the iter219 alignment-120 solution independently as a positive
control; it should satisfy the three target tolerances and the original gate.
Only previously unretained operators other than \((3,9/2,1/6)\) may be selected
for refinement.

## Refinement and decision rules

Choose at most four distinct non-retained operators with the lowest scan
objectives. For each, refine only its best sign stratum using seeds 22501–22503,
population 80, 240 generations, differential factor 0.70, crossover 0.85,
one anchor at the scan best plus 11 width-0.06 jitters. Recheck every candidate
with the same forward evaluator and thresholds.

- A target witness requires valid geometry, the original joint gate ≤ 1, and
  all three target residuals within tolerance.
- A scan or fit miss is a finite-search result only; it is not an exclusion.
- If a class passes, verify its Q closure, root, z bounds, \(|B|/M\leq2\),
  phase half-circle, and target observables from physical coordinates.
- Preserve the iter219 control; do not merge or reuse the iter224 starts.

## Resource ceiling

Coverage: 108 strata × 2,048 points = 221,184 candidate evaluations.
Refinement: at most 4 operators × 3 seeds × 80 × 241 = 231,360 evaluations.
Maximum planned total: 452,544 vectorized candidate evaluations. No common
documentation, commits, external communication, or evidence-score changes.
