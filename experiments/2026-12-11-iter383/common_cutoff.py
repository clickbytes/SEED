"""Fit two distinct scalar thresholds with a common cutoff and common masses."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT=Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event=runpy.run_path(str(ROOT/"2026-12-11-iter274"/"event_check.py"))
module,namespace=event["module"],event["namespace"]
module.decode=event["event_decode"]
profile=json.loads((ROOT/"2026-12-11-iter346"/"output-profile.txt").read_text())
bracket=json.loads((ROOT/"2026-12-11-iter368"/"output-turning.txt").read_text())
first,last=profile["grids"][-1]["roots"][:2]
left,right=bracket["final_1600_direct_bracket"]
_,light,heavy=profile["fixed_observables_portal_light_heavy"]
y=math.sqrt(2*heavy*light*1e-9)/246.22
target=math.sqrt(first["cutoff_GeV"]*left["cutoff_portal"][0])
units=np.array([1e-3,1e-5])
grids=[]
for steps in (400,800):
    rows=[]
    pairs=[((first["scalar_GeV"],first["portal"]),(left["scalar_GeV"],left["cutoff_portal"][1])),
           ((right["scalar_GeV"],right["cutoff_portal"][1]),(last["scalar_GeV"],last["portal"]))]
    for endpoints in pairs:
        seed=np.mean(np.log(endpoints),axis=0)
        lo=[math.log(endpoints[0][0]),math.log(.01)]
        hi=[math.log(endpoints[1][0]),math.log(.2)]
        def inputs(*args):
            return replace(event["old_inputs"](*args),steps=steps,m_nu=light*1e-9)
        def evaluate(point):
            threshold,portal=np.exp(point)
            module.M_PL_GEV=target
            return module.decode(inputs(threshold,portal,y))
        def residual(point):
            out=evaluate(point)
            return np.array([out["state"][4],out["beta_lambda"]])/units
        h=1e-4
        def jac(point):
            return np.column_stack([(residual(point+d)-residual(point-d))/(2*h) for d in h*np.eye(2)])
        fit=least_squares(residual,seed,jac=jac,bounds=(lo,hi),ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=30)
        threshold,portal=np.exp(fit.x)
        out=evaluate(fit.x)
        checks=residual(fit.x)*units
        assert max(abs(checks))<1e-8 and abs(out["M_N"]/heavy-1)<1e-12

        # Forward replay with cutoff free, independently optimizing κ and cutoff.
        def replay_residual(point):
            endpoint,k=np.exp(point)*[target,portal]
            module.M_PL_GEV=endpoint
            res=module.decode(inputs(threshold,k,y))
            return np.array([res["state"][4],res["beta_lambda"]])/units
        def replay_jac(point):
            return np.column_stack([(replay_residual(point+d)-replay_residual(point-d))/(2*h) for d in h*np.eye(2)])
        replay=least_squares(replay_residual,[1e-5,-1e-5],jac=replay_jac,max_nfev=12,
                             ftol=1e-12,gtol=1e-12,xtol=1e-12)
        physical=np.exp(replay.x)*[target,portal]
        assert max(abs(replay_residual(replay.x)*units))<1e-8 and max(abs(replay.x))<1e-7
        rows.append({"scalar_GeV":float(threshold),"portal":float(portal),"fixed_cutoff_GeV":target,
                     "heavy_GeV":float(out["M_N"]),"residuals":checks.tolist(),"active_mask":fit.active_mask.tolist(),
                     "direct_nfev":fit.nfev,"replayed_cutoff_portal":physical.tolist()})
    grids.append({"steps":steps,"roots":rows,"portal_relative_contrast_pct":100*(rows[1]["portal"]/rows[0]["portal"]-1)})
print(json.dumps({"fixed_light_eV":light,"fixed_heavy_GeV":heavy,"target_cutoff_GeV":target,"grids":grids},indent=2))
