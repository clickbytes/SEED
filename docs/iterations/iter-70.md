# Iteration 70 plan (2026-12-06): symmetry finder on a hand-written Lagrangian corpus

Layer 3b, instrument first (as iteration 60 did for limits). Corpus: 12 Lagrangians written by me with the known conserved quantities written down BEFORE running (list below). Finder: for each coordinate q, test whether dL/dq = 0 (cyclic coordinate, so the conjugate momentum is conserved) and whether dL/dt = 0 (energy conserved). Controls: for each Lagrangian, a perturbed copy with a term k*q (or k*t) added for the coordinate or for time; the finder must NOT report that symmetry.

Registered targets: recall of the written conserved quantities at least 90%; false-positive rate on the perturbed copies at most 10%. Corpus written with the answer in view; this checks the instrument only.

Ground truth (name: conserved): free particle: p, E; harmonic oscillator: E; Kepler in polar (r, phi): E, L_phi; central potential 1/r^2: E, L_phi; particle in uniform gravity (x, y): p_x, E; projectile in 3D: p_x, p_z, E; two free particles (x1, x2): p_x1, p_x2, E; coupled oscillators via (x1 - x2): E; Atwood machine: E; pendulum: E; charged particle in a uniform magnetic field (gauge A = (0, B x)): p_y, E; driven oscillator with explicit time: none.
