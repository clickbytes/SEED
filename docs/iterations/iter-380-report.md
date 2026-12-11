# Iteration 380 report · two CKM row constraints in the reduced chart

Status: complete

Probe 419 applied the coordinate elimination from 378 to all 22 classes left unresolved by 370. The reduced chart excluded **seven more classes** in both alignments and orientations at the unchanged depth of 14. Together with 370, this leaves 15 of 29 classes unresolved at the second exact 317 target.

The seven newly excluded representatives are \((3,2/3,1)\), \((3,1,2/3)\), \((3,3/2,2/3)\), \((3,2,1/2)\), \((9/2,1/2,3)\), \((9/2,3,1/2)\) and \((6,6,2/3)\). The extra third-row condition did not exclude a further operator. It did reduce terminal boxes from 86,825 to 78,319 across the 88 paired same-budget charts. For the closest alternate \((9/2,3,2/3)\), the four charts went from 1,876–2,012 remaining boxes to 1,762–1,777. That operator is still unresolved, not feasible by inference.

The new gate-aware contraction uses the CKM row relation \(|V_{td}|^2=S_tR^2/(1+R^2)\), where \(S_t=a_2^2+b_2^2\) in the up-sector coefficient convention of 198. It checks the resulting affine relation in the same down rotation variables as the first-row \(|V_{us}|\) gate. A box can survive the combined CKM test only if one discrete up-sign choice remains consistent with both enclosures. The bounds are outward and use the same padded 317 target inputs as 370/378. All six archived verified points satisfy both row tests at their independently replayed CKM coordinates. No new empirical evidence or claim beyond those fixed branches and chart bounds.

Reproduce with `python experiments/2026-12-11-iter380/two_ckm_rows.py`. [Full output](../../experiments/2026-12-11-iter380/output-two-ckm-rows.txt).
