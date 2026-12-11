"""Re-solve scalar profiles for two independently selected edge mass combinations."""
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
saved = json.loads((ROOT / "2026-12-11-iter316" / "output-band.txt").read_text())
heavy = saved["center"]["mass_GeV"]
selected = [row for row in saved["witnesses"] if row["width"] == .003 and row["verified"]]
assert len(selected) == 2
units = [1e-3,1e-5]


groups=[]
for anchor in selected:
    endpoint0,k0,light = anchor["cutoff_GeV"],anchor["portal"],anchor["light_eV"]
    y = math.sqrt(2*light*1e-9*heavy)/246.22
    bounds = ([math.log(2.43e18/endpoint0),-2.],[math.log(1.22e19/endpoint0),2.])
    grids=[]
    for steps, exponents in [(800,list(range(3,10))),(400,[3,6,9])]:
        rows=[]
        for branch in ([n for n in exponents if n>=6], list(reversed([n for n in exponents if n<6]))):
            seed = [0.,0.]
            for exponent in branch:
                scalar = float(10**exponent)
                def evaluate(point):
                    endpoint,k = np.exp(point)*[endpoint0,k0]
                    module.M_PL_GEV = endpoint
                    return module.decode(replace(event["old_inputs"](scalar,k,y),steps=steps,m_nu=light*1e-9))
                def residual(point):
                    out = evaluate(point)
                    return np.array([out["state"][4],out["beta_lambda"]])/units
                result = least_squares(residual,seed,bounds=bounds,max_nfev=40,ftol=1e-12,gtol=1e-12,xtol=1e-12)
                out = evaluate(result.x)
                endpoint,k = np.exp(result.x)*[endpoint0,k0]
                checks = [float(out["state"][4]),float(out["beta_lambda"])]
                verified = bool(max(map(abs,checks))<1e-8 and abs(out["M_N"]/heavy-1)<1e-12)
                rows.append({"scalar_GeV":scalar,"cutoff_GeV":float(endpoint),"portal":float(k),"residuals":checks,
                             "verified":verified,"active_mask":result.active_mask.tolist(),"nfev":int(result.nfev)})
                if verified:
                    seed = result.x
        rows.sort(key=lambda r:r["scalar_GeV"])
        pairs = [(a,b) for a,b in zip(rows,rows[1:]) if a["verified"] and b["verified"]]
        slopes = [{"log_portal":math.log(b["portal"]/a["portal"])/math.log(b["scalar_GeV"]/a["scalar_GeV"]),
                   "log_cutoff":math.log(b["cutoff_GeV"]/a["cutoff_GeV"])/math.log(b["scalar_GeV"]/a["scalar_GeV"])}
                  for a,b in pairs]
        brackets = [[a["scalar_GeV"],b["scalar_GeV"]] for a,b in pairs if (a["portal"]-k0)*(b["portal"]-k0)<=0]
        grids.append({"steps":steps,"roots":rows,"adjacent_log_slopes":slopes,"raw_target_brackets":brackets})
    groups.append({"portal_edge_side":anchor["side"],"target_portal":k0,"light_eV":light,"heavy_mass_GeV":heavy,"grids":grids})
print(json.dumps({"groups":groups},indent=2))
