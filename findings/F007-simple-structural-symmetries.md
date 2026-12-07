# F007: formulas show exchange symmetry and power-law scaling above a shuffled baseline (modest)

**Status:** finding, weak (2026-12-06). Sources: probes 109-111; iterations 66-68.

## Statement

In the 120 Feynman and bonus formulas: (a) 21 of the 66 formulas with two same-dimension variables are invariant under swapping a pair, against a null mean of about 9 (95% interval 5-14) when leaves are redrawn within dimension; (b) 92 of 120 formulas are a pure power of at least one variable (223 variable-pairs), against a null of 84.8 (interval 81-90), and 95% of the exponents are in {1, -1, 2, -2}.

## Scaling symmetries beyond units (iteration 79)

40 of 118 formulas have at least one scaling symmetry beyond the unit rescalings, against a null of 31.2 [27, 35]; 20 of the 40 are not pure monomials (Gaussians, `E/kT`-type arguments, homogeneous sums). The same object as the regime parameters of iteration 62.

## Replication

Iteration 74, own 166-equation corpus (registry dimensions): exchange symmetry 7 of 30 eligible against null 3.0 [0, 5]; power law in one variable 150 of 166 against 145.1 [140, 148]; exponents 86% in {1, -1, 2, -2}. Same direction, same small margins; not an independent source.

## Caveats

- The nulls are strong and step-like (iteration 67: the exchange null is about 9 at every redraw probability), so the margin is not a calibrated effect size.
- Dimension assignments are mine; the corpora are textbook-family; the properties themselves are well known to physicists (symmetric forces, proportionalities, inverse-square laws). The measured part is how much of the corpus has them.
- These are symmetries of formulas, not of Lagrangians: no conservation law, no continuous symmetry, no equations of motion are involved (layer 3b is still open).

## External check (iterations 91 and 94)

Power law in some variable on 66 equations parsed from Wikipedia lists: 52 against null 48.3 [44, 53] (97.5th percentile 53): **not above** the null. Exchange symmetry and scaling beyond units need dimensions, which the external tables did not provide (2 of 66 equations annotated). F007 is **not confirmed** on external data. (The first run of this check said the gate was met because of a parser bug; retracted.)

## Check with the authors' units (iteration 99)

With dimensions from the Udrescu-Tegmark `units.csv` (a third-party copy) instead of my assignments: exchange symmetry 23 of 57 eligible against null 9.9 [7, 13]; scaling beyond units 39 of 117 against 30.5 [26, 35]. Both gates still met. The objection that the dimensions are mine no longer applies to the Feynman and bonus formulas; the corpus remains textbook-family, and the Wikipedia external set did not confirm the power-law result.

## Power of the external test (added after iteration 120)

At the rate of the first source (76.7%) the Wikipedia set of 66 equations was expected to give 50.6 power laws; the gate "above 53" had power 0.20 and 52 were observed. The run could not have confirmed the finding. Sizes for 80% power: 33 formulas for exchange symmetry, 136 for scaling beyond units, 246 for the power-law share (`experiments/2026-12-07-analysis120/power.py`).

## Second independent source (iteration 122): undecided

On the QUDT definitions the three tests were run and were all under the power threshold fixed before the run, so none can pass or fail: exchange symmetry 2 of 12 eligible against a null of 1.0 [0, 2] (power 0.78); power law in some variable 135 of 153 (88%) against a leaf-shuffle null of 96.7 [86, 107], and 73 of 83 against a dimension-class null of 68.8 [66, 72] on the dimensioned list (power 0.64); scaling beyond units 19 of 83 against 13.9 [11, 17] (power 0.69). The direction is that of the first source in all three; the high power-law share is expected in a population of products and quotients. F007 stays supported by one source of laws. Report: [`iter-122-report.md`](../docs/iterations/iter-122-report.md).

## What would withdraw it

A second independent corpus with no excess over the same nulls.

## Statistics (iteration 130)

With units that are not mine and 1,000 draws instead of 100: exchange symmetry 23 of 57, none of 1,000 draws reaches 23, p = 0.0010 (null mean 9.8, 99th percentile 15); scaling beyond units 39 of 117, one draw reaches 39, p = 0.0020 (null mean 30.7, 99th percentile 36). Both pass a Bonferroni correction over the 21 gated tests, not one over all 169 probes.
