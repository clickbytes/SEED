# Iteration 229 · phase diagnostic with angular tolerances

Status: complete

Keeping the original mass scale and splitting-ratio interval, the full solar/reactor angle tolerance box from 221 widens the target relative phase enclosure to 81.497117–85.968588° (outward rounded). This enclosure allows the angle coordinates and the two amplitude extrema to vary independently, so it remains necessary when the E17 correlation is restored. The phase increases with either amplitude and decreases with the target mass on this domain.

The saved 102 control passes both the phase test and the angle box. Each of the four saved 120 attempts fails both. The closest folded phase among them is 86.079851°, 0.111263° beyond the rounded enclosure. The results diagnose the saved points and leave global reachability open.

Reproduce with `python experiments/2026-12-11-iter229/phase_enclosure.py`. [Full output](../../experiments/2026-12-11-iter229/output-enclosure.txt).
