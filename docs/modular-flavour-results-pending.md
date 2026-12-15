# Modular flavour: two results pending the import gate (2026-12-15)

Status: **pending the import gate of [uv-session-handoff.md](uv-session-handoff.md) (step 4) and the SEED-G dependency audit.** Both results below come from an external autonomous run, archived in [`research/modular-flavour/`](../research/modular-flavour/README.md) (hashes, origin commit and maturity: [PROVENANCE.md](../research/modular-flavour/PROVENANCE.md)). They were first written as findings F009 and F010; they were moved here because the findings rule (README of `findings/`) requires a reproduction in this repository, and nothing has been rerun here. They are not findings and no sealed row depends on them. Context: [modular-flavour-phase3.md](modular-flavour-phase3.md).

## A. Minimal modular lepton grammars with three or four parameters fit neutrino data and fit random targets as well (negative, with a null; evidence maturity 2)

Sources: `D1_stage3_gcp.py`, `D1_stage3_polish.py`, `D1_stage4_seesaw.py`, `D1_stage4b_rescan.py` in `research/modular-flavour/`.

### Statement
For A4 and S4 modular-invariant lepton models fitted to five NuFIT 6.0 observables:
- with the modulus tau alone (P = 2): 19 Weinberg-operator models (14 distinct), no survivor (minimum chi2 274);
- with generalised CP and two extra real couplings (P = 4): 24 models (at most 21 distinct classes); all 24 reach chi2 <= 7.2, and **10 of 10 random targets** are fitted as well by the same search;
- with a type-I see-saw (P = 3): the two predictive A4 see-saw models x 17 charged-lepton structures = 2 x 17 combinations (about 5 independent survivors); 22 of 34 reach chi2 <= 11.83, and **7 of 10 random targets** are fitted by at least one combination.

Counts: "186 models" is the size of the census, not the number fitted. The census holds at most 167 distinct models; the fits above cover 19 + 24 + 34 combinations.

A fit of these families to the measured neutrino data therefore carries no evidence for the grammar.

### Controls and their limits
- Random targets (10 per family): drawn uniformly in a box: mass-splitting ratio r in 0.01 to 0.05, two of the three sin^2 theta in 0.2 to 0.8, the third (sin^2 theta13) in 0.01 to 0.06, delta in 0 to 360 degrees, with NuFIT-size errors. **The control used a weaker search (6 starts x 300 iterations) than the data fit**; a stronger search can only raise the fitted fraction of random targets, but the two rates are not strictly comparable.
- Validation of the generators against published models (reproduction to 1e-4 and 7.6e-5).
- A mock-recovery control passed 2 of 4 with 8 starts; non-passing chi2 values are upper bounds.

### Caveats
- P is below the observable count only nominally; the effective degrees of freedom are smaller (discrete choices), so pass thresholds are not p values.
- Nelder-Mead from random starts; the 3 combinations that moved into the pass set after the rescan show the search was the limit.
- S4 see-saw, singlet N^c with distinct weights, CP matrices other than the identity and A5 were not run.
- Archived predictions are best points of fits that cannot be distinguished from random targets; they are not predictions of a tested model (see [modular-flavour-phase3.md](modular-flavour-phase3.md), section 4).
- Not reproduced here; the SEED-G dependency audit is pending.

## B. Quark-only closure: single-coupling census rows cannot give the CKM matrix from one modulus (negative; evidence maturity 2)

Sources: `experiments/K13_quark_tau.py`, `results/K13_quark_tau.json`, `experiments/K13b_a4_bounds_check.py`.

### Statement
Using the census rows of the lepton models as up-type and down-type quark mass matrices (single-coupling rows, n_i = 1) with one modulus tau, 0 of 599 (up, down) pairs fit the four CKM numbers (three angles, one phase) when tau is fitted and the **six quark mass ratios are imposed exactly** (not fitted); the best chi2 is 5224. The small mixing angles and the phase are not reachable with one modulus and one coupling per row.

This is a **quark-only** test. The link between leptons and quarks through a common tau was **not tested**.

### Checks added after review
- Convention check (K13b): K13's CKM extraction reproduces Model B of arXiv:2012.13390 (A4, Q ~ 3) to 3.5e-4 in the angles and 0.0006 degrees in delta. No bug; 0 of 599 and chi2 5224 stand. Model B fits because some rows carry two couplings; the next gate is one extra coupling per quark row.
- The analytic bounds of the earlier A4 study ([`research/electron-proton-seed/a4-composite-seed`](../research/electron-proton-seed/a4-composite-seed/README.md)) apply to Y = a D C with all rows of weight 2 and a common circulant C. They do not apply to K13's grammar (independent row weights, hierarchical rows, mixed form weights) and do not explain its closure.
- Open positive hint, not a result: Model A (arXiv 2409.15823) has lepton-only tau = -0.192 + 1.083i and quark-only tau = -0.201 + 1.057i, within about 0.03. The quark-only fit has 10 data for 10 parameters and the chance of such a coincidence was not quantified. E7 of [predictions.md](predictions.md) (Criado and Feruglio 2018, model 2) has tau = -0.2005 + 1.0578i, within 0.002 of Model A's quark-only tau; whether this is a source relation was not checked.

### Caveats
- The result is for rows with n_i = 1 and tau only. Literature models that unify leptons and quarks use 14 to 16 parameters for 22 observables, and the best joint fit in one of them (Model A) is poor (chi2 20.3 for 4 dof).
- A random-target control of the quark grammar was run with the real, tiny CKM errors, so it cannot support the sentence that the grammar is "not too flexible"; that sentence was withdrawn.
- Not reproduced here; the SEED-G dependency audit is pending.
