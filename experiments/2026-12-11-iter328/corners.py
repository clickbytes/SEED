"""Invert all four predeclared portal-light observation corners."""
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
scalar0 = event["scalar"]
center = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())["center"]
inverse = np.array(json.loads((ROOT / "2026-12-11-iter324" / "output-light-break.txt").read_text())["responses"][-1]["inverse"])
e0,k0,l0,heavy = center["endpoint_GeV"],center["portal"],center["light_eV"],center["mass_GeV"]


def fit(dx, dy, linear, scalar_limits, k, light, yukawa):
    def evaluate(point):
        end,mass = np.exp(point)*[e0,scalar0]
        module.M_PL_GEV = end
        return module.decode(replace(event["old_inputs"](mass,k,yukawa),steps=800,m_nu=light*1e-9))
    def residual(point):
        out = evaluate(point)
        return np.array([out["state"][4]/1e-3,out["beta_lambda"]/1e-5])
    lower = [math.log(2.43e18/e0),scalar_limits[0]]
    upper = [math.log(1.22e19/e0),scalar_limits[1]]
    result = least_squares(residual,np.clip(linear,np.array(lower)+1e-9,np.array(upper)-1e-9),
                           bounds=(lower,upper),xtol=1e-12,gtol=1e-12,ftol=1e-12,max_nfev=60)
    solved_end,solved_scalar = np.exp(result.x)*[e0,scalar0]
    restored = evaluate(result.x)
    checked = [float(restored["state"][4]),float(restored["beta_lambda"])]
    mass_matches = abs(restored["M_N"]/heavy-1) < 1e-12
    verified = bool(max(map(abs,checked)) < 1e-8 and mass_matches and .04 <= light <= .06)
    replay = None
    if verified:
        def replay_inputs(*args):
            return replace(event["old_inputs"](*args),steps=800,m_nu=light*1e-9)
        namespace["inputs"] = replay_inputs
        replay = event["solve"](solved_scalar,[k,yukawa]).tolist()
        assert abs(replay[0]/k-1) < 1e-8 and abs(replay[2]/heavy-1) < 1e-8
    near_bounds = [bool(min(abs(value-lo),abs(value-hi)) <= 1e-7) for value,lo,hi in zip(result.x,lower,upper)]
    return {"nonlinear_log_offsets":result.x.tolist(),"nonlinear_minus_linear":(result.x-linear).tolist(),
            "cutoff_GeV":float(solved_end),"scalar_GeV":float(solved_scalar),"natural_residuals":checked,
            "active_bounds_cutoff_scalar":near_bounds,"solver_status":int(result.status),
            "verified":verified,"forward_refit":replay}


rows=[]
for dx,dy in product((-.001,.001),(-.002,.002)):
    k,light = np.exp([dx,dy])*[k0,l0]
    yukawa = math.sqrt(2*light*1e-9*heavy)/246.22
    linear = inverse@np.array([dx,dy])
    study = {name:fit(dx,dy,linear,bounds,k,light,yukawa)
             for name,bounds in [("narrow",(-.05,.05)),("recorded",(-math.log(1000),math.log(1000)))]}
    rows.append({"output_log_offsets":[dx,dy],"portal":k,"light_eV":light,"linear_input_log_offsets":linear.tolist(),
                 "fits":study})
print(json.dumps({"fixed_heavy_GeV":heavy,"cases":rows},indent=2))
