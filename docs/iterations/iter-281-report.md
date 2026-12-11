# Iteration 281 · anchored continuation to the common CP crossing

Status: complete

The nine fixed-ratio trials from archived second-half controls produced no accepted continuation moves in the registered method. Three ratio-replaced starts still passed the original gate (all alignment 120). Their smallest maximum scaled residual was 473.268. The alignment-102 starts on this slice already failed the gate, so their smaller target residuals do not constitute feasible progress. Independent forward reconstruction ran at every saved result.

The baseline continuation from archived starts is ineffective here. To test crossing reachability, first solve for the needed charged rotation and fit it directly, or undertake a separate search with a feasibility-restoration stage. This finite failure does not invalidate the kinematic crossing.

Reproduce with `python experiments/2026-12-11-iter281/continuation.py`. [Full output](../../experiments/2026-12-11-iter281/output-crossing.txt).
