# Iteration 283 · direct charged-projector refinement

Status: complete

All four 102 starts yield independently verified crossing witnesses at zero mismatch. Their charged-projector distances are below 9.5×10⁻⁹ and forward reconstruction passes the shifted target tolerances. The four 120 starts yield no improved feasible result in this method. Their best retained projector distance is 0.02186018.

The heavy-mixing constraint is enforced independently of the continuous forward gate. The initial implementation used a penalized score for this comparison and was corrected to separate the continuous gate from the heavy cap. Numerical endpoints outside the original gate or with a worse projector score are replaced by the corresponding feasible start. The results confirm a full 102 witness, without excluding 120.

Reproduce with `python experiments/2026-12-11-iter283/refine_projector.py`. [Full output](../../experiments/2026-12-11-iter283/output-refined.txt).
