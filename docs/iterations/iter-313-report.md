# Iteration 313 · fixed atmospheric mass normalization

Status: complete

At all four preregistered reactor values (.02135, .02157, .02180, .02200), both alignments pass the original full gate and physical replay with phase fixed to 255°, atmospheric splitting fixed to 0.002514 eV² and |M_ee| fixed to 3 meV. The common solar ratio is .02965917, .02963186, .02960205 and .02957508, respectively. All four pass the recorded NuFIT scalar margins, both atmospheric one-error intervals and the JUNO one-error interval.

The best gate per alignment at sin²θ13=.02157 is 0.97949544 for 102 and 0.99458663 for 120. Fixing Δm²₃₁ thus does not remove local overlap when the ratio and angles may adjust together. This does not hold the solar splitting or atmospheric angle fixed independently across reactor points, and it establishes no continuous or statistical confidence region.

Reproduce with `python experiments/2026-12-11-iter313/fixed_mass.py`. [Full output](../../experiments/2026-12-11-iter313/output-fixed-mass.txt).
