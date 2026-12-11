# Iteration 293 · independent replay of the exact common-input pairs

Status: complete

Thirty saved model points reproduce on independent forward/Takagi evaluation, with four alignment-102 and two alignment-120 points at each of the five shared ratios. The reconstructed mixing inputs and scaled mass meet the registered numerical thresholds. Three rows, rν=0.0297, 0.0299 and 0.0302, pass all recorded separate NuFIT marginal checks and the JUNO one-error solar interval. The two higher-ratio rows fall below the scalar atmospheric interval, even though their model gates pass.

The 0.0297 shared point remains the strongest recorded overlap when the atmospheric interval is narrowed to its quoted one-error bounds. Marginal compatibility is a necessary check and supplies no common likelihood value.

Reproduce with `python experiments/2026-12-11-iter293/replay_pairs.py`. [Full output](../../experiments/2026-12-11-iter293/output-replay.txt).
