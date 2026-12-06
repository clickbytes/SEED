# Iteration 2 plan (2026-12-06): fix the instrument, then spin and exponents

Branch `iter-02`. Thresholds below were written before any iteration-2 run.

```mermaid
graph TD
  S[iter-01 report] --> A1[2A1 tie-aware recall on the same planted laws]
  S --> B1[2B1 atoms: ground-state multiplicity Z=1..36 from Madelung + Hund]
  S --> B2[2B2 nuclei v2: top-7-gaps criterion, no threshold]
  S --> E1[2E1 new path: exponent vocabulary of the corpus vs null corpora]
  A1 --> GA{tie-aware recall >= 80%, false alarms <= 5%}
  B1 --> GB{>= 90% right; Cr, Cu reported not patched}
  B2 --> GC{all seven closures with <= 3 parameters}
  E1 --> R[report]
  GA --> R
  GB --> R
  GC --> R
  R --> PR[PR, review, merge]
```

| Node | Pre-registered rule |
|---|---|
| 2A1 | Same 12 planted shapes, noises, matched null as P3b. A hit if the true shape's error <= 1.5 x the winner's error (a tie, not a miss). Also report the number of shapes within that band. Gate: recall >= 80% at noise <= 1e-3, false alarms <= 5%. |
| 2B1 | Fill subshells in Madelung order (n+l, then n) with the experimental electron count; Hund's rule inside each open subshell; multiplicity = unpaired electrons + 1. Compare with the known ground-state multiplicities for Z = 1..36. Gate: >= 90% (33 of 36). Known exceptions (Cr, Cu) are listed as outcomes, not patched. |
| 2B2 | For each (kappa, mu) on the iter-01 grid, closures = the 7 largest level gaps below N = 140 (no threshold). Gate: any grid point gives exactly {2, 8, 20, 28, 50, 82, 126}, reported with the share of the plane. |
| 2E1 | New path. Tabulate the exponents of every power-law form in the physics corpus and the null corpora; report the vocabulary (which exponents occur, how often) and compare to what a random-exponent null would give. Reported, not gated. |
