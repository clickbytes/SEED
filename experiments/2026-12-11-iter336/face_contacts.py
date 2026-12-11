"""Fit the narrow scalar-domain face contacts at fixed light and heavy masses."""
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

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar0 = event["scalar"]
center = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())["center"]
matrix = json.loads((ROOT / "2026-12-11-iter324" / "output-light-break.txt").read_text())["responses"][-1]
inverse = np.array(matrix["inverse"])
e0,k0,l0,heavy = center["endpoint_GeV"],center["portal"],center["light_eV"],center["mass_GeV"]


rows=[]
for light_log,face in product((-.002,0.,.002),(-.05,.05)):
    light = l0*math.exp(light_log)
    scalar = scalar0*math.exp(face)
    yukawa = math.sqrt(2*light*1e-9*heavy)/246.22
    linear_portal = (face-inverse[1,1]*light_log)/inverse[1,0]
    linear_cutoff = inverse[0]@np.array([linear_portal,light_log])

    def inputs(*args):
        return replace(event["old_inputs"](*args),steps=800,m_nu=light*1e-9)

    def evaluate(point):
        end,kappa = np.exp(point)*[e0,k0]
        module.M_PL_GEV = end
        return module.decode(inputs(scalar,kappa,yukawa))

    def residual(point):
        out = evaluate(point)
        return np.array([out["state"][4]/1e-3,out["beta_lambda"]/1e-5])

    fit = least_squares(residual,[linear_cutoff,linear_portal],
                        bounds=([math.log(2.43e18/e0),-.01],[math.log(1.22e19/e0),.01]),
                        ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=60)
    out = evaluate(fit.x)
    portal = k0*math.exp(fit.x[1])
    checks = [float(out["state"][4]),float(out["beta_lambda"])]
    assert max(map(abs,checks)) < 1e-8 and abs(out["M_N"]/heavy-1) < 1e-12 and .04 <= light <= .06
    namespace["inputs"] = inputs
    replay = event["solve"](scalar,[portal,yukawa])
    assert abs(replay[0]/portal-1) < 1e-8 and abs(replay[2]/heavy-1) < 1e-8
    rows.append({"light_log_offset":light_log,"scalar_log_face":face,"light_eV":light,
                 "scalar_GeV":scalar,"cutoff_GeV":module.M_PL_GEV,"portal":portal,
                 "linear_log_cutoff_portal":[float(linear_cutoff),float(linear_portal)],
                 "nonlinear_log_cutoff_portal":fit.x.tolist(),"natural_residuals":checks,"forward_replay":replay.tolist()})
print(json.dumps({"fixed_heavy_GeV":heavy,"contacts":rows},indent=2))
