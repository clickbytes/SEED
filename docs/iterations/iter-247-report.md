# Iteration 247 · finite log-response determinant

Status: complete

Order the inputs as log endpoint scale and log scalar mass, and outputs as log κ and log (y_N). For each of the two rectangles between adjacent endpoint scales, choose the edge for the endpoint secant and the edge for the scalar secant independently. All eight two-by-two matrices have strictly negative determinant. Allowing every printed root to vary within half its last decimal place gives the outward-rounded determinant hull **[−0.004702041885, −0.001926384692]**. The calculation bounds each slope separately before taking interval products and a difference. This drops correlations from shared corners and can only widen the rounding enclosure.

The two finite response directions are therefore linearly independent on every tested edge choice, a stronger statement than comparing the magnitude of the portal and Yukawa changes separately. The matrices are secants spanning the recorded endpoint and scalar changes. The test allows no inference about the determinant of a continuum Jacobian, behavior outside the grid, or uncertainties in the recorded RG approximations.

The script uses the hashed L11 snapshot and parsed roots from [240](iter-240-report.md). The component-wise changes are documented in [245](iter-245-report.md).

Reproduce with `python experiments/2026-12-11-iter247/secants.py`. [Full output](../../experiments/2026-12-11-iter247/output-secants.txt).
