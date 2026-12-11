"""Profile portal and cutoff at fixed light and heavy masses on nine scalar nodes."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module = event["module"]
module.decode = event["event_decode"]
scalar0 = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter343" / "output-multistart.txt").read_text())
target_k,light,heavy = saved["fixed_observables_portal_light_heavy"]
e0 = saved["clusters"][0]["refinement"]["endpoint_scalar_GeV"][0]
ys = math.sqrt(2*heavy*light*1e-9)/246.22
nodes = sorted(set([math.log(10**n/scalar0) for n in range(3,10)]+[-.05,.05]))
bounds = ([math.log(2.43e18/e0),-2.],[math.log(1.22e19/e0),2.])
units = np.array([1e-3,1e-5])


def compute(point, threshold, steps):
    endpoint,k = np.exp(point)*[e0,target_k]
    module.M_PL_GEV = endpoint
    inputs = replace(event["old_inputs"](threshold,k,ys),steps=steps,m_nu=light*1e-9)
    return module.decode(inputs)


def fit(scalar_log,steps,seed):
    threshold = scalar0*math.exp(scalar_log)
    def evaluate(point):
        state = compute(point,threshold,steps)
        return np.array([state["state"][4],state["beta_lambda"]])
    found = least_squares(lambda p:evaluate(p)/units,seed,bounds=bounds,max_nfev=40,
                          ftol=1e-12,gtol=1e-12,xtol=1e-12)
    result = compute(found.x,threshold,steps)
    endpoint,k = np.exp(found.x)*[e0,target_k]
    residuals = [float(result["state"][4]),float(result["beta_lambda"])]
    passed = bool(max(map(abs,residuals)) < 1e-8 and abs(result["M_N"]/heavy-1) < 1e-12)
    return {"scalar_log_offset":scalar_log,"scalar_GeV":threshold,"cutoff_GeV":float(endpoint),
            "portal":float(k),"cutoff_portal_log_offsets":found.x.tolist(),"residuals":residuals,
            "status":int(found.status),"nfev":int(found.nfev),"verified":passed,"active_mask":found.active_mask.tolist()}


grids=[]
for steps in (400,800):
    solutions=[]
    for branch in ([n for n in nodes if n>=0],list(reversed([n for n in nodes if n<0]))):
        seed = [0.,0.]
        for node in branch:
            row = fit(node,steps,seed)
            solutions.append(row)
            if row["verified"]:
                seed = row["cutoff_portal_log_offsets"]
    solutions.sort(key=lambda r:r["scalar_log_offset"])
    pairs = [(a,b) for a,b in zip(solutions,solutions[1:]) if a["verified"] and b["verified"]]
    slopes = [math.log(b["portal"]/a["portal"])/math.log(b["scalar_GeV"]/a["scalar_GeV"]) for a,b in pairs]
    crossings = [[a["scalar_GeV"],b["scalar_GeV"]] for a,b in pairs if (a["portal"]-target_k)*(b["portal"]-target_k)<=0]
    grids.append({"steps":steps,"roots":solutions,"adjacent_verified_log_slopes":slopes,"crossings":crossings})
print(json.dumps({"fixed_observables_portal_light_heavy":[target_k,light,heavy],"grids":grids},indent=2))
