# Iteration 174 · up-sector rotation does not recover the four tested textures

The [registered continuation](iter-174.md) replaces down-only Cabibbo mixing by the exact quark sum rule with both 1–2 rotations and zero direct 1–3 rotations. CKM then fixes tan θd to 0.2082 ± 0.0022 at the published high scale. The matrix identity passed 4,096 cases with maximum absolute error 2.67 × 10⁻¹⁵. The calculation reuses the established SVD and interval checks. [Running and matching input, eq. 31](https://arxiv.org/html/2510.01312v2).

| Published rows | Central Q | Q box | Central sin²θ23 | Rigorous lower bound |
|---|---:|---|---:|---:|
| 1, 2, 4 | 11.00042 | 10.84937–11.14166 | 1.36861 | 1.02723 |
| 3 | 11.50615 | 11.29367–11.71784 | 0.34146 | 0.22838 |

Rows 1, 2 and 4 retain some mass-ratio overlap and still imply sin²θ23 above one throughout the registered input box. Row 3 misses the observed Q range [10.25, 10.91] and requires a −8.05% relative correction at the centre. Small changes of the matching assumptions matter particularly in the first group because the conservative bound is now only 0.027 above one. The result screens the four textures under the specified common matching and exact zero rotations. Higher-dimensional operators or additional rotations would need their own predictive prescription. No candidate advances to a confirmed forecast, and no evidence bits accrue.

Run `python experiments/2026-12-10-iter174/ckm_screen.py` from the repository root. [Full output](../../experiments/2026-12-10-iter174/output-screen.txt).
