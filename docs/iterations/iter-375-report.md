# Iteration 375 report · charged-ratio trace/determinant filter

Status: complete

Probe 414 reran all 88 unresolved operator/alignment/orientation charts from 370 at the same subdivision depth, with the same original gate domain and fixed second 317 target. The **22 unresolved classes remain unresolved**. The new test was first to discard 875 intermediate boxes, but parallel comparison with 370 leaves only seven fewer unresolved terminal boxes in total, at most three per chart. Thus the new inequality is mostly redundant at this resolution. All six archived verified controls passed.

For bare charged matrix \(E_0\) with Gram \(H_0=E_0E_0^\dagger\), let \(K_0=\kappa_2(E_0)\). Then \(\operatorname{tr}H_0/\sqrt{\det H_0}=K_0+1/K_0\), equivalently \(\operatorname{tr}(H_0)^2/\det H_0=(K_0+1/K_0)^2\). The physical charged matrix is \(F^\top E_0\), where the heavy cap gives \(\kappa_2(F)\leq\sqrt5\). Ordinary submultiplicativity applied to \(F^\top E_0\) and \((F^\top)^{-1}F^\top E_0\) implies \(K/\sqrt5\leq K_0\leq K\sqrt5\), with \(K=Q/r_d\). The monotone invariant provides the necessary intersection per interval box. Evaluating it on the bare matrix avoids a tautology in which the trial \(Q\) is simply reused from the normalized target Gram spectrum.

This retained the seven complete operator exclusions of 370 under the same conditional input enclosures, and did not add to them. Remaining boxes are not physical witnesses. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter375/charged_trace.py`. [Full output](../../experiments/2026-12-11-iter375/output-charged-trace.txt).
