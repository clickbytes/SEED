# Iteration 13 plan (2026-12-06): Koide relation for quark triples, with the power of the test stated

Branch `iter-13`. Rules written before the run. Data: `data/quarks/quark-masses.json` (2014 PDG values via Wikipedia, secondary and old; mixed mass schemes).

| Node | Rule | Gate |
|---|---|---|
| 13Z2 | Q = (m1 + m2 + m3) / (sqrt m1 + sqrt m2 + sqrt m3)^2 for triples (u, c, t), (d, s, b), (c, b, t), (s, c, b). Uncertainties by Monte Carlo (200,000 draws, asymmetric Gaussians). Compare with 2/3. **Power:** the share of random log-uniform triples with the same mass ranges as the triple whose Q lies within the same 3-sigma band of 2/3 | a triple "passes" if |Q - 2/3| <= 3 sigma_Q. A pass only counts as evidence if the power-share is below 5% |
