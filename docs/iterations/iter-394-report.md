# Iteration 394 report · scalar CKM triangle filter

Status: complete

Probe 433 added the original \(\alpha\) and \(\gamma\) gate intervals to the reduced 385 filter at the exact second 317 target. All six archived verified points satisfy the scalar triangle identities at their independently replayed CKM quantities. Across all 15 remaining classes, two alignments and two orientations, the filter removed **no additional boxes** at depth 14. Both versions retained 58,574 terminal boxes. No new class exclusion follows.

For a fixed up-sign case, the reduced inverse gives the three first-column CKM squared moduli as affine functions of the two continuous down rotation invariants. Each has the same positive Gram-derived denominator. Intersect the first and third entries with the original \(|V_{us}|\) and \(R\) gates and the second entry with column normalization. If \(A=|V_{ud}V_{ub}|\), \(B=|V_{cd}V_{cb}|\) and \(C=|V_{td}V_{tb}|\), the necessary equations are \(A^2+C^2-B^2=2AC\cos\alpha\) and \(A^2+B^2-C^2=2AB\cos\gamma\). Their common Gram denominator cancels. The tests use outward enclosures and only reject for CKM if no discrete sign passes both triangle checks and the previous modulus and orientation tests.

The null pruning result only establishes that these scalar triangle enclosures were not sharp enough to add a cut at the tested resolution. It does not show the angle information is physically redundant or that any remaining class is feasible. Fourteen classes remain excluded under the earlier padded fixed-chart conditions, and 15 remain unresolved. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter394/triangle_invariants.py`. [Full output](../../experiments/2026-12-11-iter394/output-triangle-invariants.txt).
