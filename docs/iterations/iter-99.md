# Iteration 99 plan (2026-12-06): dimension-dependent tests with the authors' units

Source: `data/feynman-units/` (units.csv, FeynmanEquations.csv, BonusEquations.csv), the Udrescu-Tegmark release as copied in a public repository. For the 100 equations and the dataset's own 20 bonus formulas, every variable gets its dimension from `units.csv` by name (conversion as in iteration 98). Iteration 98 found: 446 of 465 entries agree with mine, all 100 equations homogeneous.

Steps and gates (written now):

1. **Bonus transcription check:** my 20 hand-transcribed bonus formulas (`feynman.BONUS`) against the dataset's `BonusEquations.csv`: for each, equal after the dataset's variable names are used (symbolic difference zero, or numerically equal at three random points when names match); otherwise listed with both forms. Report-only.
2. **Homogeneity of the dataset's 20 bonus formulas under the authors' units**; gate at least 95%; failures listed.
3. **Re-run with the authors' dimensions replacing mine** (the 100 Feynman equations plus the dataset's 20 bonus formulas = 120), with the original gates:
   - exchange symmetry (iteration 66): formulas with two same-dimension variables that are invariant under a swap; null: occurrence-level redraw within dimension, 100 runs; gate: real above the 97.5th percentile;
   - scaling symmetries beyond units (iteration 79): formulas with at least one; same null and gate;
   - pi census (iteration 81, Feynman part): rule classes with the length variable defined by the authors' dimension (pure length), association chi-square with 10,000 permutations; gates: classified share at least 51%, p < 0.025.
   The comparison with the earlier numbers (21 vs 8.7; 40 vs 31.2; 35 of 69 and p < 0.0001) is reported; if a gate that was met fails with the authors' dimensions, that is a retraction, written as such.
