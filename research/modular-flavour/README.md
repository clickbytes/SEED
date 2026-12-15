# Modular flavour, phase 3 import (2026-12-15)

Executable archive of an autonomous research run of the SEED programme (branches C modular flavour, plus K1 quark link, K2 asymptotic-safety Higgs, N numerology, F01 NPA). It was run in a separate working directory with its own history; this folder is a verbatim import of that tree (without its virtual environment), so that the results can be rerun here before anything is promoted.

Status: **reported calculations with archived scripts and outputs; to be reproduced in this repository.** The write-up is [`docs/modular-flavour-phase3.md`](../../docs/modular-flavour-phase3.md); the lab-notebook originals (`FINDINGS.md`, `FINAL.md`, `PROGRESS.md`, `REVIEW_phase3.md`, `LOG.md`, `PLAN.md`) are kept here unchanged, in the style of that working directory (they use the names K1.., D1.., N0.. for steps).

## Layout
- `experiments/` frozen-spec scripts (the specification and pass/fail criterion are in each docstring, written before the run). Core: `census_modular.py` (186 A4/S4 models), `census_seesaw.py` (12 valid A4 see-saw models), `gcp_basis.py`, `D1_stage1..4b_*.py`, `V01_benchmark_W2.py`, `K13_quark_tau.py`, `K22*_as_higgs*.py`, `N0*_*.py`, `F01_npa_chsh.py`.
- `results/` one JSON per script, plus `records.jsonl` (measured fields) that `scoring.py` turns into the reward.
- `sources/` data and equations copied verbatim from papers (extraction check files `*_check.md`: 33 MATCH, 0 MISMATCH, 2 NOT FOUND for the modular benchmarks; 37 of 37 for the quark data).
- `scoring.py`, `build_records.py`, `research.py`, `STATE.json`: the engine that ranks branches.

## Rerun
From this folder, with `numpy`, `scipy`, `sympy`, `mpmath` (see `requirements.txt`; the pinned file is a full `pip freeze`, only these four are needed for the scripts below):

```
python experiments/V01_benchmark_W2.py        # reproduces a published A4 benchmark to 1e-4 (control; run this first; about 5 s on 16 cores)
python experiments/census_modular.py          # census of 186 models (not timed here)
python experiments/census_seesaw.py           # 14 see-saw models, about 5 s
python experiments/D1_stage3_gcp.py           # minutes to tens of minutes on 16 cores (not timed)
python experiments/D1_stage4_seesaw.py        # 2566 s measured on 16 cores
```

Scripts write to `results/` relative to their own folder. Scripts that use many starts use `multiprocessing.Pool(14)`: lower it on smaller machines. Runtimes were measured on 16 cores.

## Known limits (do not skip)
- Per-model chi2 of the multi-start fits are upper bounds on the true minima (Nelder-Mead from 40-120 random starts; positive controls failed for some combinations). Quote pass sets, not single values.
- `K22_as_higgs.py` uses a linearised matching (R08F) extrapolated about 2 GeV in the top mass; `K22b` adds an alpha_s nuisance with alpha_s = 0.1180 +- 0.0009 typed from memory, not from a source file.
- The N05 and N05b GUT inputs are double-extracted data from `sources/`; the window of the null in N05b is a free choice and moves the p value from 0.15% to 10%.
- Nothing here is a sealed row and nothing changes `docs/predictions.md`.
