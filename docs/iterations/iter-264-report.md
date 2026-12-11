# Iteration 264 · common-scale exact-angle center test

Status: complete

At the common atmospheric scale 0.002520101933256 eV² both independently reconstructed configurations reach 3.0000000000 meV with the prescribed central angles and phase. The 102 fit gives gate 0.718750 and a maximum scaled residual 1.41×10⁻⁸. The reused 120 solution gives gate 0.983528.

The two witnesses require different solar splittings at this scale. The 102 point gives 7.3735554×10⁻⁵ eV² and 120 gives 7.7619140×10⁻⁵ eV², about 5.27% above 102. Consequently the common atmospheric normalization and target observables do not imply a common neutrino spectrum. The result is a pair of saved solutions with finite numerical accuracy. It does not show that simultaneous agreement at one common solar splitting is impossible.

Reproduce with `python experiments/2026-12-11-iter264/center_pair.py`. [Full output](../../experiments/2026-12-11-iter264/output-pair.txt).
