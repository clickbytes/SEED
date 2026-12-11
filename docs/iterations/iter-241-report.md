# Iteration 241 · fixed-coordinate quark-sign control

Status: complete

Sixteen deterministic replays, from four saved unit-coordinate points and four sign choices, kept exact matching. All eight original-gate passes were independently reconstructed. Changing the second sign at fixed coordinates changed gate admission in every pair, with the opposite-second-sign gates at 17.65–18.62. Changing only the first sign preserved original-gate admission in the tested controls. The gates matched to displayed precision for these admitted pairs, but all four had distinct observables. The mass shift going from first plus to first minus was +0.00012294 to +0.00013602 meV and the CP phase shift was −0.00187617 to −0.00146337 degrees.

| Saved coordinates | Full target passes | Effect of first-sign reversal among the admitted pair |
|---|---|---|
| 223 common scan point | none | Changes observables without approaching the full target |
| 232 best | (+,+), (−,+) | Both pass, masses 2.999193589 and 2.999317809 meV |
| 235 best | (−,−) | (+,−) falls to 2.998877069 meV, below 2.999 |
| 235 balanced | (−,−) | (+,−) falls to 2.998974968 meV, below 2.999 |

The (+,+) replay at the 232 point is a new verified witness in this series, with gate 0.915852723, phase 104.98220139° and heavy mixing 1.922827666. The total comparison yields four full-target witnesses across three quark-sign classes in the main operator. Gate coincidence at fixed coordinates is therefore insufficient for merging either pair. This comparison establishes failure of coordinate-wise equivalence, while leaving any more general observable-preserving reparameterization open. All four signs are retained.

Reproduce with `python experiments/2026-12-11-iter241/sign_replay.py`. [Full output](../../experiments/2026-12-11-iter241/output-signs.json).
