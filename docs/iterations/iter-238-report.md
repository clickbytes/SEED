# Iteration 238 · joint mass, angle and nuisance buffer

Status: complete

Physical-coordinate reconstruction verifies ten points with positive slack across all eight tested constraints. The strongest attained common slack is 0.009471929, or approximately 0.947%. Its mass is 2.999009471929 meV, leaving 0.000009471929 meV to the lower edge. Its splitting ratio is 0.030791475264, giving 0.000008524736 to the upper edge. Gate and heavy mixing ratio are 0.954663011 and 1.947668096, respectively. Their raw margins are 0.045336989 and 0.052331904.

The three angle tolerances, mass and splitting-ratio constraints all contribute the smallest margin at this point. The CP phase retains 80.9% of its tolerance. This deliberately balances normalized margins, whereas 235's measurable-margin control prioritizes a larger mass margin. The local solver's terminal status is not a certificate. An independently reconstructed point establishes simultaneous feasibility for the specified constraints.

Reproduce with `python experiments/2026-12-11-iter238/joint_margin.py`. [Full output](../../experiments/2026-12-11-iter238/output-joint-margin.txt).
