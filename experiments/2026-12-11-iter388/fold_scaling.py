"""Verify paired roots approaching the numerical scalar turning point."""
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
module=event["module"]
module.decode=event["event_decode"]
profile=json.loads((ROOT/"2026-12-11-iter346"/"output-profile.txt").read_text())
bracket=json.loads((ROOT/"2026-12-11-iter368"/"output-turning.txt").read_text())
_,light,heavy=profile["fixed_observables_portal_light_heavy"]
y=math.sqrt(2*heavy*light*1e-9)/246.22
left,right=bracket["final_1600_direct_bracket"]
first=profile["grids"][-1]["roots"][0]
base=np.exp(np.mean([np.log([r["cutoff_portal"][0],r["scalar_GeV"],r["cutoff_portal"][1]]) for r in (left,right)],axis=0))
units=np.array([1e-3,1e-5])
h=1e-4


def residual(point,steps):
    endpoint,scalar,k=np.exp(point)*base
    module.M_PL_GEV=endpoint
    out=module.decode(replace(event["old_inputs"](scalar,k,y),steps=steps,m_nu=light*1e-9))
    assert abs(out["M_N"]/heavy-1)<1e-12
    return np.array([out["state"][4],out["beta_lambda"]])/units


def stationary(point):
    dk=(residual(point+[0,0,h],800)-residual(point-[0,0,h],800))/(2*h)
    ds=(residual(point+[0,h,0],800)-residual(point-[0,h,0],800))/(2*h)
    return np.r_[residual(point,800),ds[1]-dk[1]*ds[0]/dk[0]]


def stationary_jac(point):
    return np.column_stack([(stationary(point+d)-stationary(point-d))/(2*h) for d in h*np.eye(3)])


fixed=least_squares(stationary,[0.,0.,0.],jac=stationary_jac,
                    bounds=([-.01,math.log(left["scalar_GeV"]/base[1]),-.1],
                            [.01,math.log(right["scalar_GeV"]/base[1]),.1]),
                    max_nfev=24,ftol=1e-11,gtol=1e-11,xtol=1e-11)
assert max(abs(stationary(fixed.x)))<1e-8, (fixed.x,stationary(fixed.x),fixed.message)
lim=np.exp(fixed.x)*base
depth=math.log(first["cutoff_GeV"]/lim[0])
assert depth>0
rows=[]
for fraction in (.125,.25,.75):
    z=depth*fraction
    cutoff=lim[0]*math.exp(z)
    for steps in ((800,400) if fraction==.25 else (800,)):
        roots=[]
        for side in (-1,1):
            edge=(1000,lim[1]) if side<0 else (lim[1],1e4)
            guess=fixed.x[1]+side*math.sqrt(fraction)*.5
            bounds=([math.log(edge[0]/base[1]),-.2],[math.log(edge[1]/base[1]),.2])
            guess=np.clip(guess,bounds[0][0]+1e-7,bounds[1][0]-1e-7)
            def f(point):
                return residual(np.r_[math.log(cutoff/base[0]),point],steps)
            def jac(point):
                return np.column_stack([(f(point+d)-f(point-d))/(2*h) for d in h*np.eye(2)])
            fit=least_squares(f,[guess,fixed.x[2]+.03*(guess-fixed.x[1])],jac=jac,bounds=bounds,
                              max_nfev=24,ftol=1e-12,gtol=1e-12,xtol=1e-12)
            restored=np.exp(fit.x)*base[1:]
            check=f(fit.x)*units
            assert max(abs(check))<1e-8
            roots.append({"scalar_portal":restored.tolist(),"natural_residuals":check.tolist(),
                          "nfev":fit.nfev,"active_mask":fit.active_mask.tolist()})
        separation=np.log(np.array(roots[1]["scalar_portal"])/roots[0]["scalar_portal"])
        rows.append({"depth_fraction":fraction,"steps":steps,"log_depth":z,"cutoff_GeV":cutoff,"roots":roots,
                     "log_separation_scalar_portal":separation.tolist(),"separation_over_sqrt_depth":(separation/math.sqrt(z)).tolist()})
print(json.dumps({"reference_cutoff_scalar_portal":lim.tolist(),"reference_equations_scaled":stationary(fixed.x).tolist(),
                  "original_log_depth":depth,"pairs":rows},indent=2))
