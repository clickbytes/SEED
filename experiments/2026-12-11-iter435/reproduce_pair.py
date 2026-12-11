"""Reproduce the two same-cutoff thresholds with a separate optimizer at 1600 RK steps."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import root

ROOT=Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event=runpy.run_path(str(ROOT/"2026-12-11-iter274"/"event_check.py"))
module,namespace=event["module"],event["namespace"]
module.decode=event["event_decode"]
source=json.loads((ROOT/"2026-12-11-iter383"/"output-common-cutoff.txt").read_text())
fold=json.loads((ROOT/"2026-12-11-iter388"/"output-fold.txt").read_text())
stationary=fold["reference_cutoff_scalar_portal"][1]
light,heavy,cutoff=source["fixed_light_eV"],source["fixed_heavy_GeV"],source["target_cutoff_GeV"]
y=math.sqrt(2*light*1e-9*heavy)/246.22
units=np.array([1e-3,1e-5])
steps=1600
module.M_PL_GEV=cutoff


def inputs(*args):
    return replace(event["old_inputs"](*args),steps=steps,m_nu=light*1e-9)


branches=[]
for index,reference in enumerate(source["grids"][-1]["roots"]):
    base=np.array([reference["scalar_GeV"],reference["portal"]])

    def evaluate(point):
        scalar,k=np.exp(point)*base
        out=module.decode(inputs(scalar,k,y))
        return out

    def f(point):
        out=evaluate(point)
        return np.array([out["state"][4],out["beta_lambda"]])/units

    h=1e-4
    def jac(point):
        return np.column_stack([(f(point+d)-f(point-d))/(2*h) for d in h*np.eye(2)])

    result=root(f,[0.,0.],jac=jac,method="hybr",options={"xtol":1e-10,"maxfev":30})
    scalar,k=np.exp(result.x)*base
    restored=evaluate(result.x)
    checks=[float(restored["state"][4]),float(restored["beta_lambda"])]
    assert max(map(abs,checks))<1e-8 and abs(restored["M_N"]/heavy-1)<1e-12
    assert (scalar<stationary) if index==0 else (scalar>stationary)
    namespace["inputs"]=inputs
    replay=event["solve"](scalar,[k*(1+1e-5),y*(1-1e-5)])
    assert abs(replay[0]/k-1)<1e-8 and abs(replay[2]/heavy-1)<1e-8
    branches.append({"scalar_GeV":float(scalar),"portal":float(k),"cutoff_GeV":cutoff,
                     "heavy_GeV":restored["M_N"],"natural_residuals":checks,"forward_replay":replay.tolist(),
                     "relative_change_from_800":(np.exp(result.x)-1).tolist(),
                     "hybrid_success":bool(result.success),"hybrid_status":int(result.status),"nfev":int(result.nfev)})
relative=100*(branches[1]["portal"]/branches[0]["portal"]-1)
absolute=branches[1]["portal"]-branches[0]["portal"]
comparison={str(row["steps"]):{"absolute_portal_gap":row["roots"][1]["portal"]-row["roots"][0]["portal"],
                              "relative_portal_contrast_pct":row["portal_relative_contrast_pct"]} for row in source["grids"]}
print(json.dumps({"fixed_light_eV":light,"fixed_heavy_GeV":heavy,"target_cutoff_GeV":cutoff,
                  "steps":steps,"roots":branches,"absolute_portal_gap":absolute,
                  "relative_portal_contrast_pct":relative,"comparison":comparison},indent=2))
