# Iteration 363 · one-phase identity for matrix-modulus contrasts

Status: complete

For a rank-two Majorana spectrum write q_a=U_a2 U_a3*, E=q_e² and R_a=q_a/q_e. Then

`|M_ab|² = m2² |U_a2 U_b2|² + m3² |U_a3 U_b3|² + 2 m2 m3 Re(E R_a R_b)`.

At common oriented PMNS parameters and spectrum the first two terms and each R_a are common. Fixing |M_ee| fixes Re E. Therefore the contrast Δ|M_ab|² is proportional to Im(R_a R_b), with the same proportionality constant −2 m2 m3 ΔIm(E) at a given target. When Im R_μ is nonzero, a single eμ contrast reconstructs the other squared-modulus contrasts.

All 322 direct comparisons from 361 pass this reconstruction, with maximum discrepancy 1.26×10⁻¹⁰ meV² and maximum inter-alignment row-ratio difference 1.30×10⁻¹². The five contrast entries are not five independent adjustable directions at fixed inputs. Measurements of multiple channels could still provide consistency information if they were available and their joint errors were modeled. The identity assumes zero lightest mass and a common physical CP orientation.

Reproduce with `python experiments/2026-12-11-iter363/redundancy.py`. [Full output](../../experiments/2026-12-11-iter363/output-redundancy.txt).
