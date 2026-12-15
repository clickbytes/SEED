# F009: minimal modular-flavour grammars with three or four parameters fit neutrino data and fit random data as well

**Status:** finding, negative, with a null (2026-12-15). Sources: [`docs/modular-flavour-phase3.md`](../docs/modular-flavour-phase3.md); scripts and outputs in [`research/modular-flavour/`](../research/modular-flavour/README.md) (`D1_stage3_gcp.py`, `D1_stage3_polish.py`, `D1_stage4_seesaw.py`, `D1_stage4b_rescan.py`). Imported from an external run, **not yet reproduced in this repository.**

## Statement
For A4 and S4 modular-invariant lepton models (186 Weinberg-operator models and 12 valid A4 see-saw models), fitted to five NuFIT 6.0 observables:
- with the modulus tau alone (P = 2, 19 models, 14 distinct) no model survives (minimum chi2 274);
- with generalised CP and two extra real couplings (P = 4, 24 models) all 24 reach chi2 <= 7.2, and **10 of 10 random targets** drawn uniformly in a box of plausible values (not only near NuFIT) with NuFIT-size errors are fitted as well by the same search;
- with a type-I see-saw (P = 3, the only two predictive A4 see-saw models x 17 charged-lepton structures) 22 of 34 combinations reach chi2 <= 11.83, and **7 of 10 random targets** are fitted by at least one combination.
A fit of these families to the measured neutrino data therefore carries no evidence for the grammar.

## Controls
Random targets (10, drawn uniformly in a box of plausible values, e.g. 0.2 to 0.8 for the mixing sines, with NuFIT-size errors) with the same search; validation of the generators against published models (reproduction to 1e-4 and 7.6e-5); a mock-recovery control (passed 2 of 4 with 8 starts, which is why the non-passing combinations are upper bounds).

## Caveats
- The family is P below the observable count only nominally; the effective degrees of freedom are smaller (discrete choices), so the pass thresholds are not p values.
- Nelder-Mead from random starts: chi2 of non-passing combinations are upper bounds; the 3 combinations that moved into the pass set after the rescan show the search was the limit.
- S4 see-saw and singlet N^c with distinct weights, and CP matrices other than the identity, were not implemented; A5 was not run.
- Predictions archived in the write-up are best points of fits that cannot be distinguished from random targets; they are not predictions of a tested model.
