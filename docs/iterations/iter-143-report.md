# Iteration 143 report (2026-12-07): SEED-03, do the gauge couplings meet?

Plan: [`iter-143.md`](iter-143.md), committed before the run. Script and output: `experiments/2026-12-07-iter143/unify143.py`, `output-unify143.txt`. Probe 183 (provisional).

## Result

| | D_min | scale | pairwise crossings |
|---|---:|---|---|
| MSSM control (one loop above 1 TeV) | 0.0112 | 1.5e16 GeV | 1.1e16, 1.4e16, 2.0e16 GeV |
| Standard Model (three loops) | 0.0767 | 1.8e14 GeV | 1.1e13, 1.8e14, 2.9e16 GeV |

**The instrument gate U-G0 was not met**: the control reaches the right scale (1.5e16 GeV, inside 1e15 to 1e17) but D_min = 0.0112, above the registered 0.01 (the one-loop MSSM curves are about 1% apart at their best point, as is known). By the rule written in the plan, nothing is read, and the gate is not loosened afterwards. **No verdict on SEED-03 is recorded.**

Described only, not gated: the Standard Model gives D_min seven times that of the control, and its three pairwise crossings are spread over three orders of magnitude (1e13 to 3e16 GeV), which is the usual statement that the Standard Model couplings approach each other without meeting; `seed-function.md` section 4 already says so from the figure.

## What would be needed to close it

A control with a threshold stated as achievable (for instance 0.02, set before the run), or a two-loop supersymmetric control; either is a new plan, not an edit of this one.
