"""Seek additional endpoint roots for one verified portal/light/heavy triple."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import qmc

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module = event["module"]
module.decode = event["event_decode"]
scalar0 = event["scalar"]
center = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())["center"]
truth = json.loads((ROOT / "2026-12-11-iter324" / "output-light-break.txt").read_text())["holdout"]
k,light,heavy = truth["portal"],truth["light_mass_eV"],truth["restored_heavy_mass_GeV"]
y = math.sqrt(2*heavy*light*1e-9)/246.22
e0 = center["endpoint_GeV"]
lo = np.array([math.log(2.43e18/e0),-math.log(1000)])
hi = np.array([math.log(1.22e19/e0),math.log(1000)])
units = np.array([1e-3,1e-5])


def compute(point, steps):
    endpoint,scalar = np.exp(point)*[e0,scalar0]
    module.M_PL_GEV = endpoint
    inputs = replace(event["old_inputs"](scalar,k,y),steps=steps,m_nu=light*1e-9)
    return module.decode(inputs)


def residual(point, steps):
    out = compute(point,steps)
    return np.array([out["state"][4],out["beta_lambda"]])


def fit(start, steps):
    found = least_squares(lambda p: residual(p,steps)/units,start,bounds=(lo,hi),ftol=1e-11,gtol=1e-11,
                          xtol=1e-11,max_nfev=24)
    end = compute(found.x,steps)
    raw = [float(end["state"][4]),float(end["beta_lambda"])]
    verified = bool(max(map(abs,raw)) < 1e-8 and abs(end["M_N"]/heavy-1) < 1e-12)
    return {"start_log_offsets":start.tolist(),"end_log_offsets":found.x.tolist(),
            "endpoint_scalar_GeV":(np.exp(found.x)*[e0,scalar0]).tolist(),"residuals":raw,
            "verified":verified,"status":int(found.status),"nfev":int(found.nfev),
            "active_mask":found.active_mask.tolist()}


starts = lo+(hi-lo)*qmc.Halton(d=2,scramble=False).random(13)[1:]
checks = [fit(start,400) for start in starts]
control = fit(np.array(truth["true_log_offsets"]),400)
assert control["verified"]
clusters = []
for index,result in enumerate([*checks,control]):
    if not result["verified"]:
        continue
    point = np.array(result["end_log_offsets"])
    existing = next((r for r in clusters if np.max(abs(point-r["representative"])) <= 1e-6),None)
    if existing is None:
        clusters.append({"representative":point,"members":[index]})
    else:
        existing["members"].append(index)
output=[]
for group in clusters:
    refined = fit(group["representative"],800)
    point = np.array(refined["end_log_offsets"])
    step = 1e-4
    jac = np.column_stack([(residual(point+a,800)-residual(point-a,800))/(2*step*units) for a in step*np.eye(2)])
    output.append({"member_indices_last_is_control":group["members"],"refinement":refined,
                   "scaled_jacobian":jac.tolist(),"scaled_condition_2norm":float(np.linalg.cond(jac))})
print(json.dumps({"fixed_observables_portal_light_heavy":[k,light,heavy],"log_domain":[lo.tolist(),hi.tolist()],
                  "halton_checks":checks,"control":control,"clusters":output},indent=2))
