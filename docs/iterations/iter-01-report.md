# Iteration 1 report (2026-12-06)

Plan and pre-registered thresholds: [`iter-01.md`](iter-01.md). Raw output:
`experiments/2026-12-06-iter1-controls/`. Probe rows 018-027 in
`experiments/probes.md`.

## Outcome in one table

| Node | Result | Gate |
|---|---|---|
| S0 | committed and tagged `v0.1` | done |
| P1 Balmer | `1 - 4/n^2` (same shape as `1/4 - 1/n^2`) is the best of 136,758 shapes; deviation 5e-6; p = 0.002 | **pass** |
| P2 baryons | blind integer-relation search: decuplet p = 0.41, octet p = 0.57 (chance). The real relations (Gell-Mann-Okubo 0.57%, equal spacing 0.5%) are invisible to it | reported; limitation |
| P3 planted laws | recall 75% at noise 1e-3 (needed 80%); detection 100%; false alarms 7.5% on monotone random data (needed 5%) | **fail** (strict) |
| P3b post hoc | smoothness-matched null: false alarms 0/40; recall still 75% | recall **fail**; diagnosis below |
| P4 Titius-Bode | in-sample p = 0.003, residual 2.7%; Neptune held-out error 26% | limitation: p alone calls it a law |
| **P-gate** | P1 pass, P3 fail | **fail**: earlier verdicts H4 and H1 are restricted (below) |
| A1 split | frozen: 113 train / 53 held-out; `data/splits/corpus-split-v1.json` and a test | done |
| A3 audit | 24 derivations of corpus entries from other entries; 0 inconsistencies | done |
| A4 | fixed-by-units share 64% train vs 57% held-out; 5 of the 8 held-out cross-domain classes also appear in train | consistent |
| B0 integer targets | magic numbers and noble-gas closures in `seed.atlas.shells` | done |
| B1 shells | atoms: Madelung order gives all seven closures with 0 parameters. Nuclei: at the pre-fixed gap no (kappa, mu) in the plane gives all seven (best 4); at gap 0.3 only 0.13% of the plane does | atoms **pass**, nuclei **fail** |
| F4 null corpora | fixed-by-units share: physics 61%, non-physics 19%; few shared forms | see below |

## What the P-gate failure means

1. **P3 recall is an identifiability limit, not a bug.** At noise 1e-3 the
   misses are near-ties: in the diagnostic run the true shape was rank 3 with
   error 2.0e-3 against 1.7e-3 for the winner (ratio 1.2). Two shapes that
   differ by less than the noise cannot be told apart by any method. The
   pre-registered metric ("true shape is the single best") penalises this.
   A fair metric counts a hit if the true shape is within noise of the best;
   that is **iteration 2 work and not applied retroactively**.
2. **The false-alarm problem was real and is fixed**: jitter nulls are too
   easy for smooth data. `fit.search(null="matched")` compares monotone data
   with monotone junk; 0/40 false alarms.
3. **Blind multi-number relations at the 0.5% level are undetectable** (P2).
   They were found by physics, not by search. Any result of the form "no
   relation found among N numbers at that precision" says little.
4. **The in-sample p can call a false law a law** (P4). Held-out error must
   always be printed next to it.

Consequence for `docs/verdicts.md`, applied as pre-registered: **H4 and H1
stay "not supported", with the added qualification "by an instrument whose
recall for weak multi-number relations is low, and whose single-number meter
has no recall curve yet"**. That is a weaker negative than the first pass
claimed.

## B1: a negative worth keeping

A harmonic-oscillator spin-orbit model with two parameters does not reproduce
the seven nuclear closures under a uniform gap criterion (best four, at
(kappa, mu) = (0.0475, 0.54): 2, 8, 20, 82). The classic number 28 emerges only
for a small gap (0.3) and in 0.13% of the plane, which is tuning, not
composition. The oscillator alone gives 2, 8, 20, 40, 70, 112. Atoms behave
the other way: the Madelung rule gives 2, 10, 18, 36, 54, 86, 118 with no
parameters. So for the composition-operator question: **an operator that
reproduces integers exists for atoms and does not, in this simple form, for
nuclei.** Known physics says nuclei need a realistic well and the ordering of
levels, which is more than the two-parameter family.

## F4: is form sharing special to physics?

| Measure | Physics (166) | Non-physics (31: chemistry, biology, economics) |
|---|---:|---:|
| fixed by units up to one number | 61% | 19% |
| genuine functions | 20% | 58% |
| cross-domain classes | 25 | 5 |

Two readings, one firm and one weak:

- **Firm:** physics is special in how much dimensional analysis does. Where
  units carry meaning (kinematic, electromagnetic, gravitational relations)
  most laws are one number from fixed. Chemistry, biology and economics are
  dominated by functions of dimensionless ratios (saturation, exponential
  decay, logistic forms). This sharpens the H1 result: shared forms in physics
  are mostly the footprint of dimensional analysis plus a few principles.
- **Weak:** the non-physics corpus is 31 equations, written by one author.
  Cross-domain overlap there is small (one shared power-law class, a trivial
  product), but with that sample size it is not evidence either way.

## Graph of the iterations that follow

```mermaid
graph TD
  I1([iteration 1 done]) --> I2

  subgraph I2[Iteration 2: fix the instrument, then magnetism]
    I2A1[2A1 tie-aware recall metric, rerun P3c] --> G2A
    I2A2[2A2 recall curve for the single-number meter] --> G2A
    I2A3[2A3 symmetry-informed grammar: does it find GMO and decuplet spacing?] --> G2A
    G2A{G2A: recall >= 80% tie-aware, false alarms <= 5%}
    I2B1[2B1 atoms: ground-state spin and para/diamagnetism for Z = 1..36 from Madelung + Hund] --> G2B
    I2B2[2B2 nuclei v2: ranked-gap criterion, then finite-well levels] --> G2B
    G2B{G2B: >= 90% of atoms right, exceptions flagged not hidden}
    I2C1[2C1 residual hunter over the ledger]
    I2C2[2C2 try to source PDG values]
    I2D[2D FAFO boxes: F1 anthropic null, F3 Dirac numbers, F6 MDL]
    I2L[2L second prior-art pass]
  end

  G2A -- pass --> I3
  G2A -- fail --> I2R[I2R widen grammar or accept the limit, restate verdicts]
  I2R --> I3
  G2B -- pass --> I3A[3A molecules: O2 paramagnetic vs N2, from orbital filling]
  G2B -- fail --> I3N[3N write the negative: composition needs more than level filling]

  subgraph I3[Iteration 3: composition across one scale]
    I3A --> I3B[3B diamond vs graphite from band filling]
    I3B --> I3C[3C iron above / below Curie: needs an exchange term, test if a signature can carry it]
    I3N --> I3D[3D operator pilot C1: Maxwell, Poisson, Noether as operators]
    I3A --> I3D
  end

  I3C --> I4
  I3D --> I4
  subgraph I4[Iteration 4: transfer and release]
    I4A[4A cross-scale transfer, stage 9] --> I4B[4B write-up: instrument + negatives]
    I4B --> I4C[4C rename, package, release]
  end
  I4C --> V([new verdict pass, decide: continue, narrow or stop])
```

### Iteration 2 in detail (pre-registration starts when it begins)

| Node | Do | Pre-registered gate |
|---|---|---|
| 2A1 | tie classes: a hit if the true shape's error is within `k * noise` of the best (`k = 3`); rerun with matched null | tie-aware recall >= 80% at noise <= 1e-3, false alarms <= 5% |
| 2A2 | plant single numbers as short formulas at different relative precisions; plot recall against evidence budget | a curve; reported, not gated |
| 2A3 | give the integer-relation search the multiplet structure (equal spacing, mass-squared relations) as part of the grammar | finds both baryon relations with p < 0.05 or documents that it cannot |
| 2B1 | operator: fill Madelung subshells with Hund's rule, output total spin; compare with measured ground-state spins Z = 1..36 | >= 90% correct; Cr and Cu (known exceptions) must be **reported as errors**, not patched |
| 2B2 | nuclear closures with a ranked-gap criterion (top 7 gaps) and a finite-well-like level scheme | reproduces all seven with at most 3 parameters, no gap threshold tuned afterwards |
| 2C1 | for each near-composition in the ledger, tabulate the residual and candidate missing inputs | table exists; any blind hit goes to confirm mode |
| 2C2 | try to retrieve PDG values for quark masses and mixing angles | sourced or marked as unobtainable |
| 2D | F1 (anthropic null), F3 (Dirac numbers with a null), F6 (MDL of the corpus), each boxed | each box <= its stated tries, logged in probes |
| 2L | second prior-art pass, full text of the closest five papers | `prior-art.md` revised |

### Why this order

The P-gate failure says the instrument's recall is the weak point, so it goes
first. Atoms are the one place a composition operator already reproduces
integers, and spin is a direct step toward magnetism, which the concept note
named as the probe. Nuclei failed once and get one more fair attempt, with a
different, pre-declared criterion. FAFO boxes run alongside.

### Stopping conditions across iterations

- If 2A fails and cannot be repaired by a wider grammar, every earlier
  "not found" is downgraded to "not detectable at this recall", and the
  project's output is the instrument and its limits.
- If 2B1 and 2B2 both fail, ATLAS as composition-by-level-filling is closed
  and iteration 3 becomes the operator pilot (3D).
- If 3A-3C pass for three scales, the next question is the one in the concept
  note: is the operator the same across scales? That would be a real result.
