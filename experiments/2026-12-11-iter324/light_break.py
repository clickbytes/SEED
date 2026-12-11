"""Use the light mass to invert a held-out matched-heavy endpoint model."""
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
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar0 = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter312" / "output-inverse.txt").read_text())
confounded = json.loads((ROOT / "2026-12-11-iter320" / "output-confounding.txt").read_text())
center = saved["center"]
e0,y0,k0 = center["endpoint_GeV"],center["yukawa"],center["portal"]
heavy = center["mass_GeV"]


matrices = []
for rows in confounded["grids"]:
    a,b = rows[0],rows[-1]
    steps = a["steps"]
    c,d = saved["cutoff_pairs"][str(steps)]
    cutoff_partial = np.log([d["portal"]/c["portal"],d["light_eV"]/c["light_eV"]])/.04
    along = np.log([b["cutoff_GeV"]/a["cutoff_GeV"],b["light_eV"]/a["light_eV"]])/.1
    scalar_partial = np.array([0.,along[1]])-cutoff_partial*along[0]
    forward = np.column_stack((cutoff_partial,scalar_partial))
    inverse = np.linalg.inv(forward)
    matrices.append({"steps":steps,"forward":forward.tolist(),"inverse":inverse.tolist(),
                     "determinant":float(np.linalg.det(forward))})


def adapted(light=.05, fixed=None):
    def inputs(*args):
        return replace(event["old_inputs"](*args),steps=800,m_nu=light*1e-9,M_N=fixed)
    return inputs


target = np.array([.01,.025])
truth_e,truth_scalar = np.exp(target)*[e0,scalar0]
module.M_PL_GEV = truth_e
namespace["inputs"] = adapted(fixed=heavy)
fit = event["solve"](truth_scalar,[k0,y0])
portal,yukawa = map(float,fit[:2])
light = yukawa*yukawa*246.22**2/(2*heavy)*1e9
assert .04 < light < .06
inferred_yukawa = math.sqrt(2*heavy*light*1e-9)/246.22
baseline_outputs = [k0,center["light_eV"]]
linear = np.array(matrices[-1]["inverse"])@np.log(np.array([portal,light])/baseline_outputs)


def evaluate(coords):
    end,scalar = np.exp(coords)*[e0,scalar0]
    module.M_PL_GEV = end
    return module.decode(adapted(light)(scalar,portal,inferred_yukawa))


def residual(coords):
    values = evaluate(coords)
    return [values["state"][4]/1e-3,values["beta_lambda"]/1e-5]


result = least_squares(residual,linear,bounds=([math.log(2.43e18/e0),-.05],[math.log(1.22e19/e0),.05]),
                       ftol=1e-12,gtol=1e-12,xtol=1e-12)
forward = evaluate(result.x)
checked = [float(forward["state"][4]),float(forward["beta_lambda"])]
assert max(map(abs,checked)) < 1e-8 and abs(forward["M_N"]/heavy-1) < 1e-12
derivatives = matrices[-1]["inverse"]
scenarios = {str(f):abs(derivatives[0][1])*math.log1p(f) for f in (.001,.002)}
print(json.dumps({"input_order":["log_cutoff","log_scalar_threshold"],"output_order":["log_portal","log_light_mass"],
                  "responses":matrices,"holdout":{"true_log_offsets":target.tolist(),"portal":portal,
                    "light_mass_eV":light,"linear_inference":linear.tolist(),"nonlinear_inference":result.x.tolist(),
                    "absolute_log_offset_error":abs(result.x-target).tolist(),"natural_residuals":checked,
                    "restored_heavy_mass_GeV":forward["M_N"]},"linear_light_error_examples":scenarios},indent=2))
