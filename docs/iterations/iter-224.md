# Iteration 224 — constrained maximum mββ at the iter221 angle target

Probe 263. Profile the maximum effective Majorana mass for operator `(3, 9/2, 1/6)`, mirror `+1`, analytic root `1`, exact relative matching `η=0`, on the registered 221 phase/reactor/atmospheric target. This is a mass maximum, so do not impose the 221 mββ target as a constraint.

## Fixed targets and hard feasibility

- `δ = 105.0° ± 0.1°`.
- `sin²θ23 = 0.447 ± 0.0001`.
- `sin²θ13 = 0.02270457184752106 ± 0.00001`, the 221 midpoint target.
- Derived E17 solar check: `sin²θ12 = 0.31332764764391396 ± 0.0001`, with `|Uτ1|²=1/6` independently recomputed.
- The original joint gate must be `≤1`; preserve all original inverse domains and physical constraints.
- Explicitly record both limiting nuisance coordinates for every candidate: neutrino ratio `rν ∈ [0.0290, 0.0308]` and heavy-partner ratio `r ≤ 2`. Report their distances to the active boundary; do not silently relax either bound.
- Maximize `mββ` over the feasible subset. If a start does not reach that subset, report its best gate and target residuals rather than a mass maximum.

## Starts, controls and search

Use the 219 best witnesses for both alignments, all verified 223 catalogue starts for alignment 120 (signs `(+,−)` and `(−,−)`, root 1, mirror +1), and their saved 223 midpoint-continuation points. Keep each sign tuple and root fixed within its run. Add the accepted 221 alignment-102 point as a positive control for the constrained maximizer. Document each anchor ID and source file.

Run the existing 80-member, 240-generation differential-evolution settings with seeds `22401` and `22402` from every anchor. Use a lexicographic objective: first minimize the largest violation among gate and the four target residuals until feasible; among feasible points maximize `mββ`. Hard acceptance remains the thresholds above. Reconstruct every reported maximum in physical coordinates using the independent iter204 SVD/Takagi path and forward-gate calculation. The 102 control must retain a valid feasible witness; otherwise invalidate the run.

After maximization, calculate and record the folded relative Majorana phase implied by the two-term (m_{\beta\beta}) expression and each attained mass point. This is diagnostic only and does not enter the objective or feasibility gate.

Coverage is limited to the named starts, two seeds, fixed class/sign/root and η=0. A missing feasible point is a local search miss, not proof of infeasibility. No new evidence bit, independent confirmation or frozen-forecast change is assigned.

## Decision and pivot

Report the highest independently verified feasible `mββ` separately by start/sign and the pooled reached maximum, together with all active-bound margins. If 120 has no feasible profile from any registered start, retain the question as open and pivot to a certified constrained bound or wider deterministic start coverage. If it does, compare its maximum with the 102 control without turning reached maxima into global bounds.

Save only the script, full results and report under `experiments/2026-12-11-iter224/`. Include the exact CLI and state that results are overwritten on reproduction.
