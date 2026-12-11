# Iteration 251 · paired alignment-120 scan across two geometric boxes

Status: complete

Each box received 221,184 paired draws over 108 strata. The four saved 241 points were also inserted at identical conditioned coordinates, yielding six verified replay hits in each box across the sign variants. No non-anchor draw reached the full joint target. The original box gave 128 gate-passing draws and the extended box 50. Of the 120,960 extended-box geometric draws outside the original domain, all lay outside the original CKM coordinate rectangle and none passed the original gate. No random draw recovered a z below 0.13; the smallest sampled reconstructed z was 0.14358743 in the wider box. Those values describe the finite screen.

The CKM part of this result follows independently of the scan. The original shared gate enforces the original three-width interval on k and the held-out quark gate enforces the original two-width interval on R_CKM. Doubling these geometric input intervals without changing the forward gate cannot cause a point outside the measured CKM box to pass, up to numerical reconstruction tolerance. Lowering the separate z floor can still affect physical reachability.

The local minimizations each gave three independently verified endpoints out of four starts. The smallest verified z reached was 0.1856439613 in the original box and 0.1856434210 in the wider box. Both endpoints still lie inside the original geometry. The wider-box minimum had gate 0.99999999, heavy mixing 1.99999999, Q 10.2500000033 and mass 2.999000000010 meV. The outputs establish locally attained values; they do not supply a global lower bound on z or a limit on all expanded-domain solutions. Valid candidates used the raw root z and Q was recovered by the physical forward check.

Reproduce with `python experiments/2026-12-11-iter251/expanded_120.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter251/output-expanded.json).
