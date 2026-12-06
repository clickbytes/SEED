# Iteration 6 report (2026-12-06)

Plan: [`iter-06.md`](iter-06.md). Output: `experiments/2026-12-06-iter6/output-iter6.txt`. Probes 041-043. Data: `data/ionization/ionization-energies.json` (secondary source, see its `source` field).

| Node | Result | Gate |
|---|---|---|
| source check | recalled iter-5 values vs sourced table: max difference 0.026 eV for Z <= 36 | probe 039 can now cite a table |
| 6S2 frozen rule, Z = 37..54 | 14/18 = 78%; baseline 95th percentile 83% (only 3 real drops in this range, so chance is high) | **fail**: below the 80% gate and not above chance |
| 6S2b same rule, Z <= 36 (fitted region) | 30/35 = 86% (baseline 95th pct 69%) | reference only |
| 6S3 second ionisation energy | 27/33 = 82%; baseline 95th pct 70% | **pass**, partially dependent (frozen on the same electron counts) |

## Reading

- **The held-out test did not confirm the rule.** 78% is below the gate and not distinguishable from chance on 18 transitions with 3 real drops. Errors: Sr->Y (new d subshell start predicted as a drop), Tc->Ru (pairing in d predicted as a drop, repeated from iter 5), Sb->Te (p pairing predicted, no drop; with heavier atoms the pairing penalty is smaller than the nuclear-charge rise), and Pd->Ag (a real drop the rule misses because Pd's real configuration is 4d10 5s0, not Madelung's 4d8 5s2). So errors are of two kinds: *the operator's filling is wrong* (Pd, as for Cr and Cu) and *the filling is right but energies are not* (the d block).
- **Second ionisation energies pass at 82%.** The rule predicts the same kind of drops for a different observable. This is the cleanest piece of evidence for a physical pattern, but the electron counts coincide with the ones used to fix the rule, so it is a consistency check, not a held-out prediction.
- Lesson: a rule with a few binary decisions (when does pairing count) reaches 85% on 35 points easily; the held-out set was too short and too balanced against us to distinguish. A decisive test needs more atoms (second and third rows with the full IE series) and a statistic that uses the magnitude of change, not the sign.

## Next

```mermaid
graph TD
  I6([iter 6 done]) --> T1[7T1 use magnitudes: predict the size of the IE step with a Slater-screening model, zero fitted parameters]
  I6 --> T2[7T2 all ionisation series Z <= 54, all k: sign test pooled over 1000+ transitions]
  I6 --> T3[7T3 where the filling is wrong: collect the exceptions Cr Cu Nb Mo Ru Rh Pd Ag and ask whether one rule orders them]
  I6 --> T4[7T4 documentation pass: roadmap, verdicts, README, a single summary]
  T1 --> G{rank correlation with data, above Madelung-only}
  T2 --> G
  T3 --> R7[iteration 7 report, PR]
  T4 --> R7
  G --> R7
```
