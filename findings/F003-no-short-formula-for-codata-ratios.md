# F003: no short formula reproduces the precise CODATA mass ratios

**Status:** finding, negative with measured power (2026-12-06). Sources: probes 048, 051, 052, 054; iterations 8-11; `docs/summary.md` item 6 for the 4-leaf recall.

## Statement

No formula of up to 4 leaves from {1..9, pi, e} with +, -, *, /, ^ matches any of 22 precise dimensionless CODATA nucleon and lepton ratios, or 28 pairwise products and quotients of six of them, within 3 sigma of the measured value.

## Power

Planted 4-leaf formulas are recovered 95% of the time when the target is known to 1e-8 or better. Below about 1e-5 relative precision the meter cannot find a 3-leaf formula (recall 70% at 1e-5, 5% at 1e-3): for those constants the statement is "could not have been found", not "does not exist".

## Controls

Integer- and fraction-matched random nulls (after an erratum, iteration 11); look-elsewhere built in.

## Longer formulas (iteration 107, CUDA)

The enumeration was ported to the GPU (identical results at 4 leaves) and run to 6 leaves. For the 22 ratios known to 1e-9 or better, no formula of up to 5 leaves lies within 3 sigma (chance expectation 0.09). For the six known to 1.5e-10 or better, none of up to 6 leaves does (nearest 25 sigma; chance 0.04). Over all 50 targets the 6-leaf count of 3-sigma matches (31) is at chance (28.2). One corrected p of 0.003 ((mu_p/mu_N)^2) comes with a formula that is 7.8 minus a tuned term. Power: a match is informative only for u below about 1e-10 at 6 leaves, 1e-8 at 5 leaves. 7 leaves does not fit in 8 GB.

## Caveats

Only short formulas and this alphabet; longer formulas are not excluded and would need more precision than exists.
