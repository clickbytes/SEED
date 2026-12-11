# Iteration 268 · necessary solar splitting for the central lower branch

Status: complete

At exact central angles and phase, alignment 120 on the lower branch requires solar splitting at least 7.71441056×10⁻⁵ eV² (IC23 atmospheric interval) or 7.73662289×10⁻⁵ eV² (IC24). The method computes the least scale needed to reach even 2.999 meV in each of 16,384 outward ratio cells, drops cells with minimum scale above the atmospheric interval, and bounds the solar splitting by scale times ratio. The independently reconstructed 261 witness supplies a feasible upper bound of 7.76191395×10⁻⁵ eV² in both cases.

The necessary floors exceed the recorded JUNO center by 1.78675 and 1.97185 quoted solar errors respectively. These units just express distances under the stated atmospheric interval and model. They are not significances from a joint fit. The original ratio range, central engineering angles and phase remain fixed.

Reproduce with `python experiments/2026-12-11-iter268/minimum_solar.py`. [Full output](../../experiments/2026-12-11-iter268/output-solar.txt).
