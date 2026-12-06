# F003: no short formula reproduces the precise CODATA mass ratios

**Status:** finding, negative with measured power (2026-12-06). Sources: probes 048, 051, 052, 054; iterations 8-11; `docs/summary.md` item 6 for the 4-leaf recall.

## Statement

No formula of up to 4 leaves from {1..9, pi, e} with +, -, *, /, ^ matches any of 22 precise dimensionless CODATA nucleon and lepton ratios, or 28 pairwise products and quotients of six of them, within 3 sigma of the measured value.

## Power

Planted 4-leaf formulas are recovered 95% of the time when the target is known to 1e-8 or better. Below about 1e-5 relative precision the meter cannot find a 3-leaf formula (recall 70% at 1e-5, 5% at 1e-3): for those constants the statement is "could not have been found", not "does not exist".

## Controls

Integer- and fraction-matched random nulls (after an erratum, iteration 11); look-elsewhere built in.

## Caveats

Only short formulas and this alphabet; longer formulas are not excluded and would need more precision than exists.
