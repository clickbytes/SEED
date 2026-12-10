# Iteration 203 · reproduce the reciprocal CSD2 branch check

Probe 242. This documents the mathematical check already explored in chat. It is a retrospective reproduction, with no new candidate selection or evidence bits.

From the [conditioned amplitude equation](iter-177.md), the roots obey ε₋ε₊=4/25. For the larger root, obtain an outward interval enclosure over R∈[0.0290,0.0308] and cos α∈[−1,1] with 128 subdivisions per coordinate. Use the same reactor and atmospheric gates as iteration 176. A charged rotation confined to the first two rows preserves the tau probability of the heaviest state, so sin²θ23=1−Pτ3/(1−sin²θ13). Use the rank-two projector formula of [194](iter-194-report.md) to bound Pτ3 for both alignments. Check the projector arithmetic against an independent SVD sample. A disjoint atmospheric enclosure rejects the larger root within these assumptions.
