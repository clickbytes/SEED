"""Recompute the L11 scalar faces with alternative heavy-mass targets."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
from itertools import product
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
source = json.loads((ROOT / "2026-12-11-iter336" / "output-contacts.txt").read_text())
heavy0 = source["fixed_heavy_GeV"]
contacts = [r for r in source["contacts"] if r["light_log_offset"] == 0]
jac = np.array(json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())["response"])
cutoff_partial = -jac[1,1]/jac[1,0]
portal_partial = jac[0,0]*cutoff_partial + jac[0,1]


rows=[]
for face,noise in product(contacts,(-.002,.002)):
    scalar,light = face["scalar_GeV"],face["light_eV"]
    cutoff0,portal0 = face["cutoff_GeV"],face["portal"]
    heavy = heavy0*math.exp(noise)
    y = math.sqrt(2*heavy*light*1e-9)/246.22

    def inputs(*args):
        return replace(event["old_inputs"](*args),steps=800,m_nu=light*1e-9)

    def evaluate(point):
        cutoff,k = np.exp(point)*[cutoff0,portal0]
        module.M_PL_GEV = cutoff
        out = module.decode(inputs(scalar,k,y))
        return out

    def residual(point):
        out = evaluate(point)
        return [out["state"][4]/1e-3,out["beta_lambda"]/1e-5]

    linear = np.array([cutoff_partial,portal_partial])*noise
    result = least_squares(residual,linear,bounds=([math.log(2.43e18/cutoff0),-.01],[math.log(1.22e19/cutoff0),.01]),
                           ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=60)
    restored = evaluate(result.x)
    checks = [float(restored["state"][4]),float(restored["beta_lambda"])]
    assert max(map(abs,checks)) < 1e-8 and abs(restored["M_N"]/heavy-1) < 1e-12
    cutoff,k = np.exp(result.x)*[cutoff0,portal0]
    namespace["inputs"] = inputs
    replay = event["solve"](scalar,[k,y])
    assert abs(replay[0]/k-1) < 1e-8 and abs(replay[2]/heavy-1) < 1e-8
    rows.append({"scalar_face":face["scalar_log_face"],"heavy_log_offset":noise,"heavy_GeV":heavy,
                 "linear_log_cutoff_portal_shift":linear.tolist(),"nonlinear_log_cutoff_portal_shift":result.x.tolist(),
                 "shift_difference":(result.x-linear).tolist(),"cutoff_GeV":float(cutoff),"portal":float(k),
                 "natural_residuals":checks,"forward_replay":replay.tolist()})
print(json.dumps({"linear_cutoff_portal_sensitivities":[float(cutoff_partial),float(portal_partial)],
                  "cases":rows},indent=2))
