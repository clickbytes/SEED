# Iteration 119 plan (2026-12-07): the flavour sector, Koide-type relations with the look-elsewhere built in

Graph node E of the owner's step graph and candidate test 3 of the synthesis. Twenty of the 28 particle-physics inputs are flavour (iteration 112). The only relation that ever closed is Koide's for the charged leptons (0.9 sigma in iteration 103; look-elsewhere 0.19% for a family of six forms in iteration 12; quark triples failed in iteration 13). This iteration asks the question over all nine charged fermions at once.

## Data

The nine charged-fermion masses: leptons from CODATA 2022 (`data/codata-2022`), quarks as in `src/seed/ledger.py` (MS-bar values at the scales listed there, with their stated relative uncertainties). Quark masses depend on the scheme and the scale; this is a stated weakness, repeated in the limits.

## Statistics (fixed before the run)

For every triple of the nine masses (84), Koide's Q = (m1 + m2 + m3) / (sqrt m1 + sqrt m2 + sqrt m3)^2, with its uncertainty from Monte Carlo over the stated mass uncertainties (20,000 draws).
- **S1:** the number of triples with |Q - 2/3| within 2 sigma_Q of that triple's own uncertainty. This counts quark triples fairly (their uncertainty is larger) and the lepton triple strictly (tiny uncertainty).
- **S2:** the smallest value over the 84 triples of |Q - 2/3| divided by sigma_Q (the "best z"), a look-elsewhere statistic.
- **S3 (Cabibbo):** over all ordered pairs of the nine masses (72), the smallest |sqrt(m_a / m_b) - sin(theta_C)| / sin(theta_C), with sin(theta_C) = 0.2250 (memory, flagged), to place the Gatto-Sartori-Tonin pair (d, s) among the alternatives.

## Null and gates

Null: 10,000 random sets of nine masses drawn log-uniform between the observed smallest and largest, assigned to the nine slots in random order, each slot keeping its own relative uncertainty; S1, S2, S3 computed on each.
- **Gate E1:** the observed S1 is above the null's 97.5th percentile.
- **Gate E2:** the observed best z (S2) is below the null's 2.5th percentile (a smaller best z is a closer relation).
- **Gate E3:** the observed Cabibbo deviation for (d, s) is below the null's 2.5th percentile of the smallest pair deviation.
Expectation written now: E2 is met only because of the lepton triple, E1 is not met (quark triples contribute little at their uncertainties), E3 is not met (72 pairs at a 1% scale give a close match almost always).

## Limits written now

Mass scheme and scale dependence of quark masses; the null is log-uniform, which is a guess about what a random flavour sector looks like; only gates, not claims about physics; the Cabibbo angle is from memory.
