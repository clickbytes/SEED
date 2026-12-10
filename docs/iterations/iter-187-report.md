# Iteration 187 · E17 compatibility is easier to show than 10 net bits

The [registered calculation](iter-187.md) compares a hypothetical future Gaussian measurement centred exactly at T=1/6 against a reference with uniform CP phase, conditional on the same mixing angles and normal ordering. This reference implies density 4.69111 per unit T at the E17 value. Numerical quadrature passed both a doubled-order control and an independent midpoint calculation at the specified widths.

| Future σ(T) | Exact model centre bits | Uniform one-degree stress band centre bits |
|---:|---:|---:|
| 0.010 | 3.070 | 2.706 |
| 0.005 | 4.084 | 3.017 |
| 0.001 | 6.410 | 3.035 |
| 0.0001 | 9.732 | 3.035 |

With zero model-description cost, the exact-model widths at 10 bits after trial charge are 8.305×10⁻⁵ with one trial, 5.191×10⁻⁶ with 16, 2.864×10⁻⁶ with 29, and 4.005×10⁻¹⁰ with 207,360. They are hypothetical precision requirements, not forecasts of experimental performance or a retrospective physical trial assignment. The uniform stress-band comparison tends to 3.03472 bits at the centre when measurement noise vanishes. It is an illustrative continuous reference model on the fixed stress band, not a GUT prediction or a universal bound on all references or possible observations.

All calculations condition on fixed experimental angle centres. A real evidential assessment requires their covariance or a joint likelihood, a physical theory uncertainty and a justified trial charge. No fresh data were scored. E17 keeps its registered decision rule, including the compatibility width; that compatibility finding could be far weaker than the discovery threshold. This result leaves the discovery search open and gives a quantitative reason to seek additional prospective outputs from a constrained mechanism.

Run `python experiments/2026-12-10-iter187/conditional_bits.py`. [Full output](../../experiments/2026-12-10-iter187/output-bits.txt).
