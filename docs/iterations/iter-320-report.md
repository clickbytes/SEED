# Iteration 320 · cutoff drift at fixed portal and heavy mass

Status: complete

At fixed κ=0.0655510264 and heavy mass (4.073467×10^{13}) GeV, all six event-aware roots pass the natural-threshold checks. The archived scalar-threshold perturbations yield the following 800-base-step cutoffs.

| Log scalar-threshold offset | Scalar threshold (GeV) | Verified cutoff (GeV) | Cutoff change | Inferred light mass (eV) |
|---:|---:|---:|---:|---:|
| −0.05 | 951229 | (9.117894×10^{18}) | +3.20136% | 0.05155795 |
| 0 | 1000000 | (8.835052×10^{18}) | 0% | 0.05106424 |
| +0.05 | 1051271 | (8.562961×10^{18}) | −3.07968% | 0.05056879 |

The finite log-cutoff to log-threshold response is −0.627929, and step doubling changes any recovered cutoff by at most (9.86×10^{-8}) relatively. Thus even a fixed portal and fixed heavy mass can coexist with different cutoffs when the scalar threshold and light mass are not independently fixed. This is a verified local confounding example in the recorded model. It carries no measurement uncertainty interpretation, and the sample neither bounds nor describes the entire set of such solutions.

Reproduce with `python experiments/2026-12-11-iter320/confounding.py`. [Full output](../../experiments/2026-12-11-iter320/output-confounding.txt).
