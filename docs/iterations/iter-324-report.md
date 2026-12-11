# Iteration 324 · adding the light mass restores a local inverse

Status: complete

At fixed heavy mass (4.073467×10^{13}) GeV, the 800-base-step response for outputs (log portal, log light mass) with inputs (log cutoff, log scalar threshold) is

| Output | Cutoff partial | Scalar-threshold partial |
|---|---:|---:|
| Log portal | +0.01939773 | +0.01218039 |
| Log light mass | +0.30656710 | −0.00121560 |

The determinant is −0.00375768634 at 800 steps and −0.00375768610 at 400 steps. The direct off-grid inverse takes the held-out portal and light mass with the fixed heavy mass, and reconstructs the hidden log offsets ((0.010000,0.025000)) to absolute errors below (8×10^{-13}). The largest natural endpoint residual is (1.06×10^{-16}). The linearized inverse on that point returned ((0.00996756,0.02500806)).

The inverse cutoff row is approximately (0.32350,dlog κ + 3.24146,dlog m_ν) at exact heavy mass. Under the local linearization, light mass errors of 0.1% and 0.2% alone correspond to cutoff log half-widths 0.00324 and 0.00648. The other inverse row is much more sensitive to κ, so these numbers do not also characterize inference of the scalar threshold. Adding an independent light mass breaks the verified confounding direction of 320 locally under the fixed model assumptions. The result gives no accuracy requirement for an actual experiment or guarantee against distinct distant solutions.

Reproduce with `python experiments/2026-12-11-iter324/light_break.py`. [Full output](../../experiments/2026-12-11-iter324/output-light-break.txt).
