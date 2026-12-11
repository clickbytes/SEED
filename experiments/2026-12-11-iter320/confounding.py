"""Vary the recorded scalar threshold while preserving portal and heavy mass."""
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
saved = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())
center = saved["center"]
e0,y0,k0 = center["endpoint_GeV"],center["yukawa"],center["portal"]
heavy = center["mass_GeV"]


def decode(steps, scalar, endpoint, yukawa, light=.05, fixed=None):
    module.M_PL_GEV = endpoint
    inputs = replace(event["old_inputs"](scalar,k0,yukawa), steps=steps,m_nu=light*1e-9,M_N=fixed)
    return module.decode(inputs)


def fit(steps, offset):
    scalar = scalar0*math.exp(offset)
    def f(logs):
        x,y = np.exp(logs)*[e0,y0]
        result = decode(steps,scalar,x,y,fixed=heavy)
        return [result["state"][4]/1e-3,result["beta_lambda"]/1e-5]
    light0 = center["light_eV"]
    bounds = ([math.log(2.43e18/e0),.5*math.log(.04/light0)],[math.log(1.22e19/e0),.5*math.log(.06/light0)])
    result = least_squares(f,[0.,0.],bounds=bounds,ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=60)
    endpoint,yukawa = np.exp(result.x)*[e0,y0]
    light = float(yukawa*yukawa*246.22**2/(2*heavy)*1e9)
    natural = decode(steps,scalar,endpoint,yukawa,light)
    residuals = [float(natural["state"][4]),float(natural["beta_lambda"])]
    assert max(map(abs,residuals)) < 1e-8 and abs(natural["M_N"]/heavy-1) < 1e-12
    assert .04 <= light <= .06 and 2.43e18 <= endpoint <= 1.22e19
    return {"steps":steps,"log_scalar_offset":offset,"scalar_GeV":scalar,"cutoff_GeV":float(endpoint),
            "log_cutoff_offset":float(result.x[0]),"portal":k0,"yukawa":float(yukawa),
            "light_eV":light,"heavy_mass_GeV":natural["M_N"],"natural_residuals":residuals,
            "status":int(result.status),"nfev":int(result.nfev)}


grids = [[fit(steps,q) for q in (-.05,0.,.05)] for steps in (400,800)]
assert abs(grids[-1][1]["log_cutoff_offset"]) < 1e-7
changes = [100*(r["cutoff_GeV"]/grids[-1][1]["cutoff_GeV"]-1) for r in grids[-1]]
maximum_step_drift = max(abs(a["cutoff_GeV"]/b["cutoff_GeV"]-1) for a,b in zip(*grids))
print(json.dumps({"grids":grids,"cutoff_changes_from_center_pct":changes,
                  "maximum_step_cutoff_relative_drift":maximum_step_drift,
                  "matched_observable_log_secant":(grids[-1][2]["log_cutoff_offset"]-grids[-1][0]["log_cutoff_offset"])/.1},indent=2))
