# Iteration 383 · two scalar thresholds at the same cutoff

Status: complete

At fixed light mass 0.051218963 eV and heavy mass (4.073467×10^{13}) GeV, two distinct scalar solutions realize the predeclared cutoff (8.794054280×10^{18}) GeV.

| Branch | Scalar threshold at 800 steps | Portal at 800 steps |
|---|---:|---:|
| Before turning | 1200.531490 GeV | 0.05730850135 |
| After turning | 2998.435644 GeV | 0.05884017943 |

Both roots are interior to their separate fit intervals and pass the natural heavy threshold and endpoint conditions. The independent replays with cutoff free reproduce the shared cutoff within (6.2×10^{-14}) relatively across both resolutions. The largest direct endpoint residual is (4.58×10^{-17}). Changing from 400 to 800 base RK steps changes either scalar threshold by less than (4.5×10^{-6}) relatively and changes the relative portal contrast from 2.672663% to **2.672689%**.

The cutoff, heavy mass and light mass alone are therefore insufficient to select one scalar threshold for this verified pair. The two roots have distinguishable portal values in the model. This finite witness supplies no claim about additional solutions, observational precision or the remainder of the scalar range.

Reproduce with `python experiments/2026-12-11-iter383/common_cutoff.py`. [Full output](../../experiments/2026-12-11-iter383/output-common-cutoff.txt).
