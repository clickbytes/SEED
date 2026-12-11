"""Replay nonlinear cutoff witnesses at each prescribed portal-band edge."""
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
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())
center = saved["center"]
e0, y0, k0 = center["endpoint_GeV"],center["yukawa"],center["portal"]
heavy = center["mass_GeV"]


def adapted(light=.05, fixed=None):
    def inputs(*args):
        return replace(event["old_inputs"](*args), steps=800, m_nu=light*1e-9, M_N=fixed)
    return inputs


def bounded_fit(portal, start):
    def fun(logs):
        dx,dy = logs
        module.M_PL_GEV = e0*math.exp(dx)
        fitted = module.decode(adapted(fixed=heavy)(scalar,portal,y0*math.exp(dy)))
        return np.array([fitted["state"][4]/1e-3, fitted["beta_lambda"]/1e-5])
    lower = [math.log(2.43e18/e0), .5*math.log(.04/center["light_eV"])]
    upper = [math.log(1.22e19/e0), .5*math.log(.06/center["light_eV"])]
    result = least_squares(fun,start,bounds=(lower,upper),ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=60)
    dx,dy = result.x
    fitted_e,fitted_y = e0*math.exp(dx),y0*math.exp(dy)
    light = fitted_y*fitted_y*246.22**2/(2*heavy)*1e9
    module.M_PL_GEV = fitted_e
    natural = module.decode(adapted(light)(scalar,portal,fitted_y))
    residual = [float(natural["state"][4]), float(natural["beta_lambda"])]
    verified = bool(max(map(abs,residual)) < 1e-8 and abs(natural["M_N"]/heavy-1) < 1e-12
                    and .04 <= light <= .06 and 2.43e18 <= fitted_e <= 1.22e19)
    replay = None
    if verified:
        namespace["inputs"] = adapted(light)
        replay = event["solve"](scalar,[portal,fitted_y]).tolist()
        assert abs(replay[0]/portal-1) < 1e-8 and abs(replay[2]/heavy-1) < 1e-8
    return {"solver_success":bool(result.success),"solver_status":int(result.status),
            "nfev":int(result.nfev),"verified":verified,"cutoff_GeV":fitted_e,"log_cutoff_offset":float(dx),
            "portal":portal,"yukawa":fitted_y,"light_eV":light,"natural_residuals":residual,"forward_refit":replay}


rows=[]
for width in (.001,.003):
    for sign in (-1,1):
        portal = k0*(1+sign*width)
        dx = saved["inverse_observables_portal_heavy"][0][0]*math.log(portal/k0)
        dy = .5*saved["response"][1][0]*dx
        found = bounded_fit(portal,[dx,dy])
        rows.append({"width":width,"side":sign,"linear_log_cutoff_offset":dx,
                     "nonlinear_minus_linear":found["log_cutoff_offset"]-dx,**found})
print(json.dumps({"center":center,"witnesses":rows},indent=2))
