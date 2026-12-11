"""Predict square-root branch separations from independent local derivatives."""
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
center=json.loads((ROOT/"2026-12-11-iter388"/"output-fold.txt").read_text())
mass=json.loads((ROOT/"2026-12-11-iter368"/"output-turning.txt").read_text())
edges=json.loads((ROOT/"2026-12-11-iter404"/"output-edge-folds.txt").read_text())
reference_cases=[{"light_eV":mass["fixed_light_eV"],"heavy_GeV":mass["fixed_heavy_GeV"],
                  "cutoff_scalar_portal_ref":center["reference_cutoff_scalar_portal"],
                  "pairs":[dict(r,scaled_separation=r["separation_over_sqrt_depth"]) for r in center["pairs"]]},
                 *edges["groups"]]
units=np.array([1e-3,1e-5])
fd=1e-4


groups=[]
for case in reference_cases:
    light,heavy=case["light_eV"],case["heavy_GeV"]
    y=math.sqrt(2*light*1e-9*heavy)/246.22
    c0,s0,k0=case["cutoff_scalar_portal_ref"]
    base=np.array([c0,k0])
    target=next(r["scaled_separation"] for r in case["pairs"] if r["depth_fraction"]==.25 and r["steps"]==800)
    grids=[]
    for steps in (400,800):
        stored={}
        records=[]
        for offset in (0,-.01,.01,-.02,.02):
            scalar=s0*math.exp(offset)
            def f(point):
                endpoint,k=np.exp(point)*base
                module.M_PL_GEV=endpoint
                out=module.decode(replace(event["old_inputs"](scalar,k,y),steps=steps,m_nu=light*1e-9))
                assert abs(out["M_N"]/heavy-1)<1e-12
                return np.array([out["state"][4],out["beta_lambda"]])/units
            def jac(point):
                return np.column_stack([(f(point+d)-f(point-d))/(2*fd) for d in fd*np.eye(2)])
            seed=[0,.03*offset]
            result=least_squares(f,seed,jac=jac,bounds=([math.log(2.43e18/c0),-.1],[math.log(1.22e19/c0),.1]),
                                 max_nfev=12,ftol=1e-11,gtol=1e-11,xtol=1e-11)
            check=f(result.x)*units
            assert max(abs(check)) < 1e-8
            stored[offset]=result.x
            records.append({"log_scalar_offset":offset,"cutoff_portal_log_offsets":result.x.tolist(),
                            "natural_residuals":check.tolist(),"status":result.status,"nfev":result.nfev})
        estimates=[]
        for h in (.01,.02):
            curvature=(stored[h][0]+stored[-h][0]-2*stored[0][0])/(h*h)
            portal_slope=(stored[h][1]-stored[-h][1])/(2*h)
            assert curvature>0 and portal_slope>0
            coeff=2*math.sqrt(2/curvature)*np.array([1,portal_slope])
            estimates.append({"log_half_width":h,"cutoff_curvature":curvature,"portal_slope":portal_slope,
                              "predicted_scalar_portal_coeff":coeff.tolist(),
                              "relative_to_paired_ratio_pct":(100*(coeff/target-1)).tolist()})
        grids.append({"steps":steps,"roots":records,"estimates":estimates})
    groups.append({"light_eV":light,"heavy_GeV":heavy,"scalar_center_GeV":s0,"paired_reference_coeff":target,"grids":grids})
print(json.dumps({"groups":groups},indent=2))
