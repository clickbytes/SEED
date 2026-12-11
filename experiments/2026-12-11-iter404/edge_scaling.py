"""Reproduce the fold scaling check with the two recorded edge light masses."""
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
source=json.loads((ROOT/"2026-12-11-iter373"/"output-light-brackets.txt").read_text())
central=json.loads((ROOT/"2026-12-11-iter388"/"output-fold.txt").read_text())
central_by_fraction={r["depth_fraction"]:r["separation_over_sqrt_depth"] for r in central["pairs"] if r["steps"]==800}
units=np.array([1e-3,1e-5])
h=1e-4


def run(group):
    light,heavy=group["light_eV"],group["heavy_GeV"]
    y=math.sqrt(2*heavy*light*1e-9)/246.22
    left,right=group["direct_1600"]
    l,r=[np.log([row["cutoff_portal"][0],row["scalar_GeV"],row["cutoff_portal"][1]]) for row in (left,right)]
    ds=[row["direct_refit"][0] for row in (left,right)]
    base=np.exp(l+(r-l)*(-ds[0]/(ds[1]-ds[0])))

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

    def jacobian(fn,point):
        return np.column_stack([(fn(point+d)-fn(point-d))/(2*h) for d in h*np.eye(len(point))])

    solved=least_squares(stationary,[0.,0.,0.],jac=lambda p:jacobian(stationary,p),
                         bounds=([-.01,l[1]-math.log(base[1]),-.1],[.01,r[1]-math.log(base[1]),.1]),
                         max_nfev=18,ftol=1e-11,gtol=1e-11,xtol=1e-11)
    check=stationary(solved.x)
    lim=np.exp(solved.x)*base
    depth=math.log(group["visited_800"][0]["cutoff_portal"][0]/lim[0])
    assert max(abs(check))<1e-8 and depth>0,(light,check,depth)
    rows=[]
    for fraction in (.25,.75):
        delta=depth*fraction
        cutoff=lim[0]*math.exp(delta)
        for steps in ((800,400) if fraction==.25 else (800,)):
            roots=[]
            for side in (-1,1):
                limits=(1000,lim[1]) if side<0 else (lim[1],1e4)
                bounds=([math.log(limits[0]/base[1]),-.2],[math.log(limits[1]/base[1]),.2])
                guess=solved.x[1]+side*math.sqrt(fraction)*.5
                guess=np.clip(guess,bounds[0][0]+1e-7,bounds[1][0]-1e-7)
                def f(point):
                    return residual(np.r_[math.log(cutoff/base[0]),point],steps)
                fit=least_squares(f,[guess,solved.x[2]+.03*(guess-solved.x[1])],jac=lambda p:jacobian(f,p),
                                  bounds=bounds,max_nfev=24,ftol=1e-12,gtol=1e-12,xtol=1e-12)
                values=np.exp(fit.x)*base[1:]
                final=f(fit.x)*units
                assert max(abs(final))<1e-8
                roots.append({"scalar_portal":values.tolist(),"natural_residuals":final.tolist(),
                              "active_mask":fit.active_mask.tolist(),"nfev":fit.nfev})
            sign=np.log(np.array(roots[1]["scalar_portal"])/roots[0]["scalar_portal"])
            scaled=sign/math.sqrt(delta)
            rows.append({"depth_fraction":fraction,"steps":steps,"log_depth":delta,"cutoff_GeV":cutoff,"roots":roots,
                         "scaled_separation":scaled.tolist(),
                         "relative_to_central_pct":(100*(scaled/central_by_fraction[fraction]-1)).tolist()})
    return {"light_eV":light,"heavy_GeV":heavy,"cutoff_scalar_portal_ref":lim.tolist(),
            "stationary_residuals_scaled":check.tolist(),"total_log_depth":depth,"pairs":rows}


print(json.dumps({"groups":[run(g) for g in source["groups"]]},indent=2))
