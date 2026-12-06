# Iteration 2 report (2026-12-06)

> **Update:** the 2B2 pass was withdrawn in [iteration 3](iter-03-report.md) (3N1): without supplying k = 7, no grid point gives the real set. The 2E1 exponent vocabulary was shown there to be mostly dimensional structure.

Plan and thresholds: [`iter-02.md`](iter-02.md) (written before the runs). Output:
`experiments/2026-12-06-iter2/output-iter2.txt`. Probe rows 028-031.

| Node | Result | Gate |
|---|---|---|
| 2A1 tie-aware recall | strict recall 100/83/42/8% and tie-aware 100/100/83/50% at noise 1e-4/1e-3/1e-2/5e-2; false alarms 0/40 with the matched null | **pass** (100% at noise <= 1e-3) |
| 2B1 atoms, Z = 1..36 | 35/36 ground-state multiplicities from Madelung order + Hund; Cr wrong (predicted 5, real 7) | **pass**, Cr reported not patched |
| 2B2 nuclei v2 | seven largest gaps = {2, 8, 20, 28, 50, 82, 126} at 19 of 3,111 grid points (0.61%), e.g. (kappa, mu) = (0.055, 0.46) | **pass, with caveats below** |
| 2E1 exponent vocabulary | physics: 268 exponents, 13 distinct values, 98.5% integer or half-integer; exponent 1 is 59%, -1 is 13%; non-physics 94% | reported |

## What the passes are worth

- **2A1.** The metric changed between iteration 1 and 2 (tie-aware instead of
  strict). The iter-02 plan registered it before the run, but it was chosen
  *after seeing why P3 failed*, so this is a repaired metric, not an
  independent confirmation. At noise 1e-2 and above, recall drops (83%, 50%),
  and the band of indistinguishable shapes grows to 47: the instrument cannot
  name the law there, only the family. The P-gate caveat in `verdicts.md`
  therefore stays, narrowed: **instrument is adequate for precise single-
  variable data (noise <= 1e-3), not for noisy data.**
- **2B1.** Madelung order is textbook physics, so the operator is "known
  physics reproduced", not discovery. The honest content is the list of
  failures: Cr is wrong (the real ground state has a half-filled 4s and a
  half-filled 3d, which level-filling by one-particle energies does not give),
  and Cu is right for the wrong reason (3d9 4s2 predicted, 3d10 4s1 real, both
  have one unpaired electron). A scorer that counts only multiplicities would
  hide the Cu error; configurations should be scored next (iteration 3).
- **2B2.** This pass is **weak**. (a) "Take the 7 largest gaps" reads the
  number 7 from the answer, a leak of the target into the rule. (b) Two free
  parameters were scanned against seven numbers and only 0.6% of the plane
  works. (c) The criterion was not tuned after the failure of iter 1, but it
  was designed with the iter-1 failure in view. Treat as "a two-parameter
  family *can* contain the magic numbers", which is the known Mayer-Jensen
  result, not as a derivation. A leak-free version (k not given, or gap
  chosen by an information criterion) is queued.
- **2E1.** The physics exponent vocabulary is tiny: 98.5% integer or
  half-integer, against 33% for a uniform null on multiples of 1/6. But the
  null is naive (exponents come from dimensional analysis and definitions,
  not draws), so this is a description, not a test. The one interesting
  observation: fractional exponents like 3/4 (Kleiber) occur in biology and
  not in the physics corpus; physics' non-integer exponents are 1/2, 3/2 and
  1/3, 2/3 (single occurrences).

## Verdict update

No verdict changes. H4/H1 stay "not supported"; the instrument's weakness is
now located (noise >= 1e-2), not only asserted. The atom/nucleus asymmetry
from iteration 1 weakens: nuclei can be reproduced by a two-parameter family
with a leaked rule.

## Next (iteration 3, new roads)

```mermaid
graph TD
  I2([iter 2 done]) --> N1[3N1 leak-free nuclei: k not given, MDL choice of gaps]
  I2 --> N2[3N2 score full configurations, not multiplicities: Cr, Cu, Pd]
  I2 --> N3[3N3 exponent null from real dimensional structure: shuffle dimensions]
  I2 --> N4[3N4 molecules: bond order of N2 O2 from orbital filling]
  I2 --> N5[3N5 fractional exponents: where do 3/4, 1/3 come from? list]
  N1 --> G{passes without k}
  N2 --> G
  G --> R3[iter 3 report, PR]
  N3 --> R3
  N4 --> R3
  N5 --> R3
```
