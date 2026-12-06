# Iteration 15 report (2026-12-06)

Plan: [`iter-15.md`](iter-15.md). Output: `experiments/2026-12-06-iter15/output-iter15.txt` (produced through the new `seed experiments run iter15`). Probe 061.

| Node | Result |
|---|---|
| 15B1 MDL ranking (bits = P log2 rms + 4 (2L - 1)) | Balmer: textbook `1 - 4/n^2` ranks **1** (-44.7 bits; next best -9.8). Kepler: textbook `n^(3/2)` ranks **1** (-55.6 bits; next -15.9). Moseley: winner `n^(2 - 1/n)` (-160.1 bits, 4 leaves), then the 5-leaf interpolant of iteration 14 (-154.5); textbook `(Z-1)^2` ranks **7** (-135.3). |
| 15B3 CLI | `seed experiments list` (19 scripts) and `seed experiments run <name>`; test added |

## Reading

- **Description length repairs the Kepler/Balmer picture and shifts, not solves, Moseley.** For exact laws the MDL ranking agrees with the maximum-error ranking and widens the margin to the runner-up (the textbook form wins by 30+ bits). For Moseley it prefers a *shorter* interpolant (4 leaves) to the 5-leaf one, which is the correct direction, but still ranks the textbook shape seventh: the data are precise enough (0.1%) that (Z-1)^2, wrong by 1%, costs more in residual bits than its three leaves save.
- This is a statement about the data, not about physics: the true K-alpha law has a screening constant that is not exactly 1 and relativistic terms. A grammar with a free additive constant in n (affine in n) would rank `(n - s)^2` high; that is a grammar change (queued as 16C1), and would be reported as such.
- The values of the leaf cost (4 bits) and the rms measure of residual are conventions; the rank orders for Balmer and Kepler do not depend on them within factors of two (margins above 30 bits), the Moseley ranking does.
- Process: all earlier experiment scripts are now runnable from one entry point. Whether every script still runs on a clean checkout is untested (they were run when written).

## Next

```mermaid
graph TD
  I15([iter 15 done]) --> C1[16C1 grammar with a free shift: (n - s)^p, s fitted; does Moseley give s near 1 and p near 2?]
  I15 --> C2[16C2 smoke-run all 19 experiment scripts from a clean venv, record which still pass]
  I15 --> C3[16C3 owner checkpoint doc]
  I15 --> C4[16C4 documentation audit: README, roadmap statuses, verdicts consistency with probes 001-061]
  C1 --> G{s within 0.5 of 1 and p within 0.1 of 2}
  C2 --> R16[iteration 16 report, PR]
  C3 --> R16
  C4 --> R16
  G --> R16
```
