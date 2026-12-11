"""Bracket the scalar-axis cutoff turning point with event-aware RG evaluations."""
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
    event=runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module=event["module"]
module.decode=event["event_decode"]
source=json.loads((ROOT / "2026-12-11-iter346" / "output-profile.txt").read_text())
_,light,heavy=source["fixed_observables_portal_light_heavy"]
ys=math.sqrt(2*heavy*light*1e-9)/246.22
roots=source["grids"][-1]["roots"]
base=np.array([roots[0]["cutoff_GeV"],roots[0]["portal"]])
second=np.array([roots[1]["cutoff_GeV"],roots[1]["portal"]])
width=1e-4
units=np.array([1e-3,1e-5])
domain=math.log(10.)
bounds=([math.log(2.43e18/base[0]),-2],[math.log(1.22e19/base[0]),2])


def residual(z,point,steps):
    endpoint,k=np.exp(point)*base
    module.M_PL_GEV=endpoint
    out=module.decode(replace(event["old_inputs"](1000*math.exp(z),k,ys),steps=steps,m_nu=light*1e-9))
    assert abs(out["M_N"]/heavy-1)<1e-12
    return np.array([out["state"][4],out["beta_lambda"]])/units


def jacobian(z,point,steps):
    return np.column_stack([(residual(z,point+d,steps)-residual(z,point-d,steps))/(2*width)
                            for d in width*np.eye(2)])


def fit(z,start,steps):
    result=least_squares(lambda p:residual(z,p,steps),start,jac=lambda p:jacobian(z,p,steps),bounds=bounds,
                         max_nfev=15,ftol=1e-11,gtol=1e-11,xtol=1e-11)
    assert max(abs(residual(z,result.x,steps)*units))<1e-8
    return result.x


def solve_row(z,seed,steps,direct=False):
    point=fit(z,seed,steps)
    slope=np.linalg.solve(jacobian(z,point,steps),
                          -(residual(z+width,point,steps)-residual(z-width,point,steps))/(2*width))
    check=None
    if direct:
        high,low=(fit(z+s*width,point+s*width*slope,steps) for s in (1,-1))
        check=((high-low)/(2*width)).tolist()
    return {"log_scalar":z,"scalar_GeV":1000*math.exp(z),"root_log_offsets":point.tolist(),
            "cutoff_portal":(np.exp(point)*base).tolist(),"implicit_slopes":slope.tolist(),"direct_refit":check,
            "residuals":(residual(z,point,steps)*units).tolist()}


lower=solve_row(0.,np.zeros(2),800)
upper=solve_row(domain,np.log(second/base),800)
assert lower["implicit_slopes"][0]<0<upper["implicit_slopes"][0]
visited=[lower,upper]
for _ in range(6):
    z=(lower["log_scalar"]+upper["log_scalar"])/2
    seed=np.mean([lower["root_log_offsets"],upper["root_log_offsets"]],axis=0)
    row=solve_row(z,seed,800)
    visited.append(row)
    if row["implicit_slopes"][0]<0:
        lower=row
    else:
        upper=row
verified=[solve_row(row["log_scalar"],row["root_log_offsets"],1600,True) for row in (lower,upper)]
assert verified[0]["direct_refit"][0]<0<verified[1]["direct_refit"][0]
for row in verified:
    row["relative_cutoff_vs_original_decade_pct"]=[100*(row["cutoff_portal"][0]/node["cutoff_GeV"]-1) for node in roots[:2]]
print(json.dumps({"fixed_light_eV":light,"fixed_heavy_GeV":heavy,"visited_800":visited,
                  "final_1600_direct_bracket":verified},indent=2))
