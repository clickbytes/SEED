"""R03c-swapcheck: agent (census_modular.py) found R03c Mnu_I (paper eq.31 as transcribed) equals the covariant matrix with Y1<->Y2 swapped.
FROZEN SPEC: rerun R03c Model I (same run_model, same seeds, same calibration obs s13,r) with Mnu_I having Y1,Y2 swapped. Report min chi2 over all fits (calibration chi2 as in R03c) and observables of best point.
Original R03c verdict: Model I falsified (best s12^2 ~0.50 vs 0.308). If swapped version reaches chi2_cal<~9 AND s12/s23/delta (held-out) within 3 sigma => original falsification was a transcription artefact. Report either way.
"""
import sys, json
sys.path.insert(0, "experiments")
import numpy as np, R03c_s4_models as R
orig = R.Mnu_I
def swapped(Y):
    return orig(np.stack([Y[1], Y[0]] + list(Y[2:])))
def best(res):
    b = min(res, key=lambda r: r["chi2"]); return b
r0 = best(R.run_model("I"))
R.Mnu_I = swapped
r1 = best(R.run_model("I"))
out = {"original_best": r0, "swapped_best": r1}
json.dump(out, open("results/R03c_swapcheck.json", "w"), indent=1, default=str)
for n, r in (("orig", r0), ("swap", r1)): print(n, r["chi2"], {k: round(v, 4) for k, v in r["obs"].items()}, r["tau"])
