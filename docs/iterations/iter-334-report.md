# Iteration 334 · upper continuation beyond the nested bracket

Status: complete

The simultaneous kinematic solve recovers the 258° point missed by the nested brackets of 325 and a 259° point. Both have a full verified 102 and 120 pair, the same fixed splittings and |M_ee|=3 meV. At 259° the common reactor coordinate is 0.02353123, below the original gate ceiling 0.02362, and best full gates are 0.979518 and 0.995246. At 260° the recovered root requires reactor coordinate 0.02401208 and fails the gate from that term alone. The solver at 261° does not find a matching kinematic point; it establishes no exclusion.

Reproduce with `python experiments/2026-12-11-iter334/upper.py`. [Full output](../../experiments/2026-12-11-iter334/output-upper.txt).
