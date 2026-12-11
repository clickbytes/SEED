"""Reproduce the bounded recovery of failed high-threshold starts."""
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
same = json.loads(Path(__file__).with_name("output-edge-profiles.txt").read_text())
group = next(g for g in same["groups"] if g["portal_edge_side"] == 1)
fine,coarse = group["grids"]
start = next(r for r in fine["roots"] if r["scalar_GeV"]==1e6)
end = next(r for r in coarse["roots"] if r["scalar_GeV"]==1e9)
light,heavy = group["light_eV"],group["heavy_mass_GeV"]
y = math.sqrt(2*heavy*light*1e-9)/246.22
baseline = np.array([start["cutoff_GeV"],start["portal"]])
endpair = np.array([end["cutoff_GeV"],end["portal"]])
rows=[]
for previous in (r for r in fine["roots"] if not r["verified"]):
    scalar = previous["scalar_GeV"]
    frac = math.log(scalar/1e6)/math.log(1e3)
    seed = frac*np.log(endpair/baseline)
    def residual(point):
        x,k = np.exp(point)*baseline
        module.M_PL_GEV=x
        out=module.decode(replace(event["old_inputs"](scalar,k,y),steps=800,m_nu=light*1e-9))
        assert abs(out["M_N"]/heavy-1)<1e-12
        return np.array([out["state"][4]/1e-3,out["beta_lambda"]/1e-5])
    def jacobian(point):
        return np.column_stack([(residual(point+d)-residual(point-d))/(2e-5) for d in 1e-5*np.eye(2)])
    result=least_squares(residual,seed,jac=jacobian,bounds=([math.log(2.43e18/baseline[0]),-2],
                                                          [math.log(1.22e19/baseline[0]),2]),
                         max_nfev=20,ftol=1e-12,gtol=1e-12,xtol=1e-12)
    endpoint,k = np.exp(result.x)*baseline
    checks = residual(result.x)*[1e-3,1e-5]
    rows.append({"scalar_GeV":scalar,"cutoff_GeV":float(endpoint),"portal":float(k),"residuals":checks.tolist(),
                 "verified":bool(max(abs(checks))<1e-8),"nfev":int(result.nfev),"active_mask":result.active_mask.tolist()})
print(json.dumps({"original_verified_grid":fine["roots"],"retry_roots":rows},indent=2))
