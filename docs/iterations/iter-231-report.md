# Iteration 231 · phase and normalization sensitivity

Status: complete

At the exact 221 angles, ratio cap 0.0308 and saved 222 phase, the algebraic mass is 2.995974 meV. At the original normalization, reaching 2.999 meV requires reducing the folded relative phase by 0.169853°. At the original phase it requires multiplying the atmospheric mass scale by 1.001010, which changes m3² by 5.08145×10⁻⁶ eV². The central 3.000 meV needs about 0.226025° or a scale multiplier of 1.001344.

These are distinct conditional perturbations. They show why the existing fixed-scale tests should remain separate from any future robustness profiling in the mass normalization. They supply no evidence that alignment 120 can actually make either perturbation while preserving the joint fit.

Reproduce with `python experiments/2026-12-11-iter231/normalization.py`. [Full output](../../experiments/2026-12-11-iter231/output-normalization.txt).
