"""Iteration 21: profile of the free-shift Moseley fit against the rounding noise of the data."""
from __future__ import annotations

import numpy as np

Z = np.arange(12, 31, dtype=float)
E = np.array([1.254, 1.487, 1.740, 2.014, 2.308, 2.622, 2.957, 3.314, 3.692, 4.091, 4.511, 4.952, 5.415, 5.899, 6.404, 6.930, 7.478, 8.048, 8.639])
unit = 0.001                                    # last digit
round_rel = (unit / 2) / E                      # worst-case relative rounding per point
rms_round = float(np.sqrt(np.mean((round_rel / np.sqrt(3)) ** 2)))   # uniform rounding error: rms = half-width / sqrt 3
print(f"rounding noise of 4-digit data: rms {rms_round:.3%} (relative)")
print(f"{'p':>6}{'best s':>9}{'rms':>9}{'rms / noise':>13}")
for p in np.arange(1.8, 2.301, 0.02):
    best = (9, 0)
    for s in np.arange(0, 3, 0.002):
        r = np.log(E) - p * np.log(Z - s)
        rms = np.sqrt(np.mean((r - r.mean()) ** 2))
        if rms < best[0]:
            best = (rms, s)
    print(f"{p:>6.2f}{best[1]:>9.3f}{best[0]:>9.3%}{best[0] / rms_round:>13.1f}")
