# Iteration 232 · verified 120 point inside the target interval

Status: complete

Refinement from the ten feasible 120 points recorded in 224 produced ten independently verified points at about 2.999317809 meV. The largest attained value is 2.999317809237465 meV, inside the registered mass interval 2.999–3.001 meV. Its reconstructed phase is 104.98072326°, with gate 0.91585272, heavy mixing 1.92284985, and splitting ratio 0.0308. The scaled atmospheric, reactor and solar residuals are approximately −1, +1 and +1, all strictly within the unbuffered tolerance. The separate physical reconstruction yields 2.9993178092374784 meV.

All SLSQP calls terminated with a non-success status. Their exit status supplies no optimality certificate. The forward reconstructions verify feasibility and establish that the registered tolerance region intersects the explored alignment-120 family. The result changes the interpretation of the earlier finite search misses. It leaves reachability of the exact central point open.

This local refinement uses SciPy 1.18.1 in the system Python. Reproduce with `python experiments/2026-12-11-iter232/refine.py`. [Full output](../../experiments/2026-12-11-iter232/output-refinement.txt).
