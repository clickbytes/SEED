# Iteration 98 plan (2026-12-06): the authors' own units for the Feynman equations

Found after the owner said he did not know where the file is: `Targets/Feynman_with_units/units.csv` in the public repository `jpbruneton/QDSR` (a copy of the Udrescu-Tegmark release): for every variable name, units as exponents of (m, s, kg, K, V). `data/feynman-units/` holds it with the equation tables. This is the first dimension source for the Feynman set that is not mine.

Conversion, fixed now: volt = kg m^2 s^-3 A^-1, so a variable with exponents (m, s, kg, K, V) has M = kg + V, L = m + 2V, T = s - 3V, I = -V, Th = K, N = 0 in the project's base.

1. **Validation of my assignments** (`feynman.ASSIGN` against the authors' units, per variable and equation, by variable name): report the number of agreeing variable entries and list every disagreement. No gate beyond reporting; every disagreement is either my error or a convention difference, to be sorted by reading.
2. **Homogeneity under the authors' units** of the 100 equations (the checker of `feynman.dim_of`): number of homogeneous equations; failures listed. Gate: at least 95% homogeneous (their dataset is published as dimensionally consistent); failures are shown whether they come from the data, the conversion, or my parse.
3. If 1 and 2 pass: iteration 99 re-runs the dimension-dependent tests (F001 unit-fixed share against the vocabulary null, F007 exchange symmetry and scaling beyond units, F008 pi census) with the authors' dimensions replacing mine, with the gates of the original iterations.
