# Iteration 433 · modulus bounds on the wider angular gate

Status: complete

Combining the wider 430 sign certificate with the mean-square contrast arithmetic gives directed lower bounds of **4.1162 meV for eμ** and **3.8021 meV for eτ**, rounded down, on the full wider angular rectangle. Both covers use all 4,096 tiles and keep the original 425 phase, ratio, normalization and ee constraints. No E17 pruning is used. Each direct archive consistency control exceeds the corresponding bound.

These are robust lower bounds wherever a common rank-two target on the (+,−) branch realizes the inputs, not evidence that such a pair exists at every physical angle or that either channel is measurable. They deliberately do not extrapolate to the higher-phase (+,+) branch or to additional absolute mass.

Reproduce with `python experiments/2026-12-11-iter433/wider_angles.py`. [Full output](../../experiments/2026-12-11-iter433/output-wider-angles.txt).
