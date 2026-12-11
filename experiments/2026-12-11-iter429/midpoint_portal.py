"""Verify the portal midpoint inverse independently at three RK resolutions."""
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
source=json.loads((ROOT/"2026-12-11-iter383"/"output-common-cutoff.txt").read_text())
fold=json.loads((ROOT/"2026-12-11-iter388"/"output-fold.txt").read_text())
light,heavy=source["fixed_light_eV"],source["fixed_heavy_GeV"]
y=math.sqrt(2*light*1e-9*heavy)/246.22
branches=source["grids"][-1]["roots"]
scalars=[row["scalar_GeV"] for row in branches]
portals=[row["portal"] for row in branches]
k0=sum(portals)/2
fraction=math.log(k0/portals[0])/math.log(portals[1]/portals[0])
scalar_guess=scalars[0]*math.exp(fraction*math.log(scalars[1]/scalars[0]))
base=[source["target_cutoff_GeV"],scalar_guess]
units=np.array([1e-3,1e-5])
rows=[]
for steps in (400,800,1600):
    def inputs(*args):
        return replace(event["old_inputs"](*args),steps=steps,m_nu=light*1e-9)
    def evaluate(point):
        cutoff,scalar=np.exp(point)*base
        module.M_PL_GEV=cutoff
        return module.decode(inputs(scalar,k0,y))
    def f(point):
        out=evaluate(point)
        return np.array([out["state"][4],out["beta_lambda"]])/units
    h=1e-4
    def jac(point):
        return np.column_stack([(f(point+d)-f(point-d))/(2*h) for d in h*np.eye(2)])
    result=least_squares(f,[0.,0.],jac=jac,
                         bounds=([math.log(2.43e18/base[0]),math.log(scalars[0]/base[1])],
                                 [math.log(1.22e19/base[0]),math.log(scalars[1]/base[1])]),
                         max_nfev=18,ftol=1e-12,gtol=1e-12,xtol=1e-12)
    cutoff,scalar=np.exp(result.x)*base
    out=evaluate(result.x)
    checks=[float(out["state"][4]),float(out["beta_lambda"])]
    assert max(map(abs,checks))<1e-8 and abs(out["M_N"]/heavy-1)<1e-12
    namespace["inputs"]=inputs
    replay=event["solve"](scalar,[k0*(1+1e-5),y*(1-1e-5)])
    assert abs(replay[0]/k0-1)<1e-8 and abs(replay[2]/heavy-1)<1e-8
    rows.append({"steps":steps,"cutoff_GeV":float(cutoff),"scalar_GeV":float(scalar),"portal":k0,
                 "scalar_vs_log_interpolant_pct":100*float(scalar/scalar_guess-1),
                 "cutoff_vs_branch_pct":100*float(cutoff/base[0]-1),
                 "cutoff_vs_stationary_pct":100*float(cutoff/fold["reference_cutoff_scalar_portal"][0]-1),
                 "scalar_vs_stationary_pct":100*float(scalar/fold["reference_cutoff_scalar_portal"][1]-1),
                 "residuals":checks,"forward_replay":replay.tolist(),"active_mask":result.active_mask.tolist()})
print(json.dumps({"fixed_light_eV":light,"fixed_heavy_GeV":heavy,"portal_midpoint":k0,
                  "log_interpolated_scalar_GeV":scalar_guess,"rows":rows},indent=2))
