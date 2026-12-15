# F010: one modulus shared by the quark rows cannot reproduce the CKM matrix at zero extra parameters

**Status:** finding, negative (2026-12-15). Sources: [`docs/modular-flavour-phase3.md`](../docs/modular-flavour-phase3.md); `research/modular-flavour/experiments/K13_quark_tau.py`, `results/K13_quark_tau.json`. Imported from an external run, **not yet reproduced here.**

## Statement
Using the census rows of the lepton models as up-type and down-type quark mass matrices (single-coupling rows, n_i = 1) with one modulus tau, 0 of 599 (up, down) pairs fit the six quark masses, three CKM angles and the CP phase; the best chi2 is 5224. The small mixing angles and the phase are not reachable with one modulus and one coupling per row.

## Controls
The quark inputs were extracted twice from the sources (37 of 37 values agree); the charged-lepton machinery is the one validated on the lepton benchmarks. A mock-recovery check was run after the census, not as part of the script, and is disclosed in the notebook.

## Caveats
- The result is for rows with n_i = 1 and tau only. Literature models that unify leptons and quarks use 14 to 16 parameters for 22 observables, and the best joint fit in one of them (Model A) is poor (chi2 20.3 for 4 dof); the gate with one extra coupling in one row was not run.
- A random-target control of the quark grammar was run with the real, tiny CKM errors, so it cannot support the statement that the grammar is "not too flexible"; that sentence was withdrawn.
