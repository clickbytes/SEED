"""Reproduce the low-threshold cutoff-turning bracket at both saved edge light masses."""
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
source=json.loads((ROOT/"2026-12-11-iter351"/"output-edge-profiles.txt").read_text())
units=np.array([1e-3,1e-5])
width=1e-4


def bracket(group):
    light,heavy=group["light_eV"],group["heavy_mass_GeV"]
    y=math.sqrt(2*heavy*light*1e-9)/246.22
    first,second=group["grids"][0]["roots"][:2]
    base=np.array([first["cutoff_GeV"],first["portal"]])
    bounds=([math.log(2.43e18/base[0]),-2],[math.log(1.22e19/base[0]),2])

    def residual(z,point,steps):
        x,k=np.exp(point)*base
        module.M_PL_GEV=x
        inp=replace(event["old_inputs"](1000*math.exp(z),k,y),steps=steps,m_nu=light*1e-9)
        out=module.decode(inp)
        assert abs(out["M_N"]/heavy-1)<1e-12
        return np.array([out["state"][4],out["beta_lambda"]])/units

    def jac(z,point,steps):
        return np.column_stack([(residual(z,point+d,steps)-residual(z,point-d,steps))/(2*width)
                                for d in width*np.eye(2)])

    def fit(z,start,steps):
        answer=least_squares(lambda p:residual(z,p,steps),start,jac=lambda p:jac(z,p,steps),bounds=bounds,
                             max_nfev=15,ftol=1e-11,gtol=1e-11,xtol=1e-11)
        assert max(abs(residual(z,answer.x,steps)*units))<1e-8
        return answer.x,answer.nfev,answer.status

    def row(z,seed,steps,direct=False):
        point,nfev,status=fit(z,seed,steps)
        slope=np.linalg.solve(jac(z,point,steps),-(residual(z+width,point,steps)-residual(z-width,point,steps))/(2*width))
        check=None
        if direct:
            pplus,_,_=fit(z+width,point+width*slope,steps)
            pminus,_,_=fit(z-width,point-width*slope,steps)
            check=((pplus-pminus)/(2*width)).tolist()
        return {"log_scalar":z,"scalar_GeV":1000*math.exp(z),"root_log_offsets":point.tolist(),
                "cutoff_portal":(np.exp(point)*base).tolist(),"implicit_slopes":slope.tolist(),
                "direct_refit":check,"residuals":(residual(z,point,steps)*units).tolist(),
                "nfev":nfev,"solver_status":status}

    lower=row(0.,np.zeros(2),800)
    upper=row(math.log(10),np.log(np.array([second["cutoff_GeV"],second["portal"]])/base),800)
    visited=[lower,upper]
    if lower["implicit_slopes"][0]<0<upper["implicit_slopes"][0]:
        for _ in range(6):
            trial=row((lower["log_scalar"]+upper["log_scalar"])/2,
                      np.mean([lower["root_log_offsets"],upper["root_log_offsets"]],axis=0),800)
            visited.append(trial)
            if trial["implicit_slopes"][0]<0:
                lower=trial
            else:
                upper=trial
    direct=[row(r["log_scalar"],r["root_log_offsets"],1600,True) for r in (lower,upper)]
    return {"light_eV":light,"heavy_GeV":heavy,"visited_800":visited,"direct_1600":direct,
            "confirmed_opposite_signs":bool(direct[0]["direct_refit"][0]<0<direct[1]["direct_refit"][0])}


print(json.dumps({"groups":[bracket(g) for g in source["groups"]]},indent=2))
