# Iteration 243 · chart dependence of the L11 heavy mass

Status: complete

The six recorded L11 roots agree with (M_N=y_N^2 v^2/(2m_\nu)), using the source inputs (v=246.22) GeV and (m_\nu=0.05) eV. The largest relative discrepancy from the printed masses is 0.04282%, and all six rounded input and output intervals overlap after conversion.

| Fixed scalar threshold | Log change in heavy mass, full/reduced endpoint | Twice the log change in (y_N) | Difference |
|---|---:|---:|---:|
| (10^3) GeV | 0.891464848 | 0.891527883 | −0.000063035 |
| (10^9) GeV | 0.938909544 | 0.938395596 | +0.000513948 |

Both differences are compatible with zero using the printed rounding intervals. The endpoint solver selects a boundary-specific Yukawa coupling in a model that supplies the light mass. The heavy mass is then linked algebraically by the seesaw relation. It is not a second independently selected quantity in these runs. Holding that Yukawa fixed and lowering the input light mass from 0.05 to 0.01 eV multiplies the translated heavy mass by five. That counterfactual does not establish that the same Yukawa still solves the RG constraints.

The code checks the hash of the L11 snapshot preserved in 240. The source definitions are `THEORY-OF-OBJECTIVITY/analysis/l11-tangency/run.py` and `archive/handover/seed_lambda/seed_lambda.py` at the revision documented in [240](iter-240-report.md).

Reproduce with `python experiments/2026-12-11-iter243/decompose.py`. [Full output](../../experiments/2026-12-11-iter243/output-decomposition.txt).
