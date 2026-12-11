"""Recompute branch points at both ends of each prescribed cutoff band."""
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

ROOT=Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event=runpy.run_path(str(ROOT/"2026-12-11-iter274"/"event_check.py"))
module=event["module"]
module.decode=event["event_decode"]
source=json.loads((ROOT/"2026-12-11-iter388"/"output-fold.txt").read_text())
profile=json.loads((ROOT/"2026-12-11-iter368"/"output-turning.txt").read_text())
cutoff0,scalar0,portal0=source["reference_cutoff_scalar_portal"]
light,heavy=profile["fixed_light_eV"],profile["fixed_heavy_GeV"]
y=math.sqrt(2*heavy*light*1e-9)/246.22
units=np.array([1e-3,1e-5])
width=1e-4


def fit(target, base_pair, step_factor, side):
    module.M_PL_GEV=target
    base=np.array([scalar0,portal0])
    start=np.log(np.array(base_pair["scalar_portal"])/base)*math.sqrt(step_factor)
    if side==0:
        limits=([math.log(1000/scalar0),-.2],[0.,.2])
    else:
        limits=([0.,-.2],[math.log(1e4/scalar0),.2])
    def residual(point):
        s,k=np.exp(point)*base
        out=module.decode(replace(event["old_inputs"](s,k,y),steps=800,m_nu=light*1e-9))
        assert abs(out["M_N"]/heavy-1)<1e-12
        return np.array([out["state"][4],out["beta_lambda"]])/units
    def jac(point):
        return np.column_stack([(residual(point+d)-residual(point-d))/(2*width)
                                for d in width*np.eye(2)])
    result=least_squares(residual,start,jac=jac,bounds=limits,max_nfev=18,
                         ftol=1e-12,gtol=1e-12,xtol=1e-12)
    final=residual(result.x)*units
    assert max(abs(final))<1e-8
    return {"scalar_portal":(np.exp(result.x)*base).tolist(),"natural_residuals":final.tolist(),
            "active_mask":result.active_mask.tolist(),"nfev":result.nfev}


def log_gap(p,q):
    return abs(math.log(q/p))/2


cases=[]
for center in source["pairs"]:
    if center["steps"]!=800 or center["depth_fraction"] not in (.125,.75):
        continue
    depth=center["log_depth"]
    roots_by_offset={}
    for signed in (-.2,0.,.2):
        target=cutoff0*math.exp((1+signed)*depth)
        roots=center["roots"] if signed==0 else [fit(target,root,1+signed,side) for side,root in enumerate(center["roots"])]
        roots_by_offset[signed]={"target_cutoff_GeV":target,"roots":roots}
    pairs=[]
    for a,b in product(roots_by_offset,repeat=2):
        p=roots_by_offset[a]["roots"][0]["scalar_portal"][1]
        q=roots_by_offset[b]["roots"][1]["scalar_portal"][1]
        pairs.append({"cutoff_offsets_fraction":[a,b],"portal_symmetric_log_halfwidth":log_gap(p,q),
                      "portal_symmetric_relative_halfwidth":abs(q-p)/(q+p)})
    closest=min(pairs,key=lambda row:row["portal_symmetric_log_halfwidth"])
    exact=next(row for row in pairs if row["cutoff_offsets_fraction"]==[0.,0.])
    cases.append({"depth_fraction":center["depth_fraction"],"cutoff_signed_relative_band":[math.expm1(s*depth*.2) for s in (-1,1)],
                  "cutoff_log_halfwidth":depth*.2,"roots_by_offset":roots_by_offset,
                  "same_exact_cutoff_contact":exact,"sampled_band_contact":closest,"all_contact_pairs":pairs})
print(json.dumps({"fixed_light_eV":light,"fixed_heavy_GeV":heavy,"cases":cases},indent=2))
