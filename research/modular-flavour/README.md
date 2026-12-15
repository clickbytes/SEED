# Modular flavour, phase 3 import (2026-12-15)

Executable archive of an autonomous research run of the SEED programme (branches C modular flavour, plus K1 quark link, K2 asymptotic-safety Higgs, N numerology, F01 NPA). It was run in a separate working directory with its own history; this folder is a verbatim import of that tree (without its virtual environment), so that the results can be rerun here before anything is promoted.

Status: **reported calculations with archived scripts and outputs; to be reproduced in this repository; SEED-G dependency audit pending.** The write-up is [`docs/modular-flavour-phase3.md`](../../docs/modular-flavour-phase3.md); the lab-notebook originals (`FINDINGS.md`, `FINAL.md`, `PROGRESS.md`, `REVIEW_phase3.md`, `LOG.md`, `PLAN.md`) are kept here unchanged, in the style of that working directory (they use the names K1.., D1.., N0.. for steps).

## Layout
- `experiments/` frozen-spec scripts (the specification and pass/fail criterion are in each docstring, written before the run). Core: `census_modular.py` (186 A4/S4 models), `census_seesaw.py` (12 valid A4 see-saw models), `gcp_basis.py`, `D1_stage1..4b_*.py`, `V01_benchmark_W2.py`, `K13_quark_tau.py`, `K22*_as_higgs*.py`, `N0*_*.py`, `F01_npa_chsh.py`.
- `results/` one JSON per script, plus `records.jsonl` (measured fields) that `scoring.py` turns into the reward.
- `sources/` data and equations copied verbatim from papers (extraction check files `*_check.md`: 33 MATCH, 0 MISMATCH, 2 NOT FOUND for the modular benchmarks; 37 of 37 for the quark data).
- `scoring.py`, `build_records.py`, `research.py`, `STATE.json`: the engine that ranks branches.
- `PROVENANCE.md`: origin commit of the run tree, SHA-256 of every result and source file, rerun commands, evidence maturity.
- Review records: `REVIEW_phase3.md`, `REVIEW_crossrepo.md`, `REVIEW_independent.md`, `FIXLIST.md`; archived review recomputations `experiments/review_*.py`.

## Superseded wording in the notebooks
The notebook files are the run's originals. Their statements on Higgs criticality ('29 sigma', 'falsified at the natural scale', 'free scale not excluded') and on the 'lepton-quark link' are superseded by the correction section at the end of `FINDINGS.md` and by [`docs/modular-flavour-phase3.md`](../../docs/modular-flavour-phase3.md): the criticality tests are FOUNDATION forms (F1-end, F1+F2-end, tangency) whose numbers agree with this repository's E1 and lambda-verdict (`K22c_sourced_inputs.py`), and the quark census is a quark-only test.

## Second RGE implementation
`R08F_foundation_higgs_criticality.py`, `R08F2_foundation_3loop.py` and `sm_rge_parsed.py` are an independent second implementation used as a check of this repository's engine (F1-end critical top mass 170.973 GeV against E1 170.97), not an engine of this repository.

## Rerun
From this folder, with `numpy`, `scipy`, `sympy`, `mpmath` (see `requirements.txt`; the pinned file is a full `pip freeze`, only these four are needed for the scripts below):

```
python experiments/V01_benchmark_W2.py        # reproduces a published A4 benchmark to 1e-4 (control; run this first; about 5 s on 16 cores)
python experiments/census_modular.py          # census of 186 models (not timed here)
python experiments/census_seesaw.py           # 14 see-saw models, about 5 s
python experiments/D1_stage3_gcp.py           # minutes to tens of minutes on 16 cores (not timed)
python experiments/D1_stage4_seesaw.py        # 2566 s measured on 16 cores
python experiments/K13b_a4_bounds_check.py    # CKM convention control (Model B of 2012.13390)
python experiments/K22c_sourced_inputs.py     # FOUNDATION forms with sourced inputs (minutes)
```

Scripts write to `results/` relative to their own folder. Scripts that use many starts use `multiprocessing.Pool(14)`: lower it on smaller machines. Runtimes were measured on 16 cores.

## Known limits (do not skip)
- Per-model chi2 of the multi-start fits are upper bounds on the true minima (Nelder-Mead from 40-120 random starts; positive controls failed for some combinations). Quote pass sets, not single values.
- `K22_as_higgs.py` and `K22b` used memory-typed inputs (alpha_s 0.1184, MW 80.384, Mh 125.15 +- 0.24); `K22c_sourced_inputs.py` replaces them with `data/pdg-2024/values.md` values and the lab's Mh 125.20 +- 0.11. The matching is R08F's linearised (Buttazzo) form. N01 numerology targets and the quark masses in N02 are still memory-typed.
- The N05 and N05b GUT inputs are double-extracted data from `sources/`; the window of the null in N05b is a free choice and moves the p value from 0.15% to 10%.
- Nothing here is a sealed row and nothing changes `docs/predictions.md`.
