# Iteration 207 · reached mass ranges remain separate after phase stress

Status: complete

The scope is the original three components. The larger catalogue in [211](iter-211-report.md) contains exact-zero counterexamples to using the attained gap as a general alignment discriminator.

The [registered profile](iter-207.md) includes both CP half-circles, each anchored by an exact-matching witness. It keeps the original joint gate. A numerical margin of 10⁻¹⁰ in the gate protects the cutoff against rounding differences in single-point verification. Every reported endpoint is a feasible witness.

| Relative phase mismatch | Alignment 120 reached mββ | Alignment 102 reached mββ | Gap between the reached ranges |
|---|---:|---:|---:|
| Zero | 2.40857–2.71907 meV | 3.02528–3.18194 meV | 0.30621 meV |
| Up to 2° | 2.40875–2.78459 meV | 3.01435–3.18916 meV | 0.22975 meV |

These are numerical profiles of the retained components, not certified outer bounds. Only the phase deformation and the registered coordinate errors are represented. Other matching and radiative effects are outside the calculation. The detector estimate in [208](iter-208-report.md) explicitly conditions on these sampled envelopes; any counterexample from the broader catalogue changes its physical interpretation.

Reproduce with `python experiments/2026-12-11-iter207/profile_mass.py`. [Full output](../../experiments/2026-12-11-iter207/output-profile.txt).
