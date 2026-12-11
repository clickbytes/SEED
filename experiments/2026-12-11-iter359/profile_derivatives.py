"""Verify pointwise derivative signs throughout the saved scalar decade profile."""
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
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module = event["module"]
module.decode = event["event_decode"]
source = json.loads((ROOT / "2026-12-11-iter346" / "output-profile.txt").read_text())
_,light,heavy = source["fixed_observables_portal_light_heavy"]
y = math.sqrt(2*heavy*light*1e-9)/246.22
nodes = [r for r in source["grids"][-1]["roots"] if abs(math.log10(r["scalar_GeV"])-round(math.log10(r["scalar_GeV"])))<1e-8]
assert len(nodes)==7 and all(r["verified"] for r in nodes)
units=np.array([1e-3,1e-5])


results=[]
for row in nodes:
    scalar = row["scalar_GeV"]
    baseline = np.array([row["cutoff_GeV"],row["portal"]])
    control = round(math.log10(scalar)) in (3,6,9)
    comparisons=[]
    for steps in ((800,1600) if control else (800,)):
        def residual(s,p):
            endpoint,k = np.exp(p)*baseline
            module.M_PL_GEV=endpoint
            out=module.decode(replace(event["old_inputs"](scalar*math.exp(s),k,y),steps=steps,m_nu=light*1e-9))
            assert abs(out["M_N"]/heavy-1)<1e-12
            return np.array([out["state"][4],out["beta_lambda"]])/units
        limits=([math.log(2.43e18/baseline[0]),-2],[math.log(1.22e19/baseline[0]),2])
        def solve(s,start):
            out=least_squares(lambda p:residual(s,p),start,bounds=limits,max_nfev=25,ftol=1e-12,gtol=1e-12,xtol=1e-12)
            assert max(abs(residual(s,out.x)*units))<1e-8
            return out.x
        center = np.zeros(2) if steps==800 else solve(0,[0,0])
        assert max(abs(residual(0,center)*units))<1e-8
        derivs=[]
        for width in (1e-4,5e-5):
            jac=np.column_stack([(residual(0,center+d)-residual(0,center-d))/(2*width) for d in width*np.eye(2)])
            scalar_derivative=(residual(width,center)-residual(-width,center))/(2*width)
            slopes=np.linalg.solve(jac,-scalar_derivative)
            derivs.append({"log_spacing":width,"scaled_jacobian":jac.tolist(),
                           "implicit_cutoff_portal_slopes":slopes.tolist()})
        refit=None
        if steps==1600:
            width=1e-4
            refit=(solve(width,center)-solve(-width,center))/(2*width)
        comparisons.append({"steps":steps,"central_corrected_log_input":center.tolist(),"diagnostics":derivs,
                            "direct_refit_slopes":refit.tolist() if refit is not None else None})
    results.append({"scalar_GeV":scalar,"comparisons":comparisons})
print(json.dumps({"nodes":results},indent=2))
