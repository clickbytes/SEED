"""Use event-resolved numerical roots to invert the local cutoff response."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter304" / "output-overlap.txt").read_text())
node = next(r for r in saved["nodes"] if r["log_fraction"] == .8)
pair = next(r for r in saved["pairs"] if r["log_fractions"] == [.5,1.])
endpoint, heavy = node["endpoint_GeV"],pair["target_GeV"]


def adapted(steps, light=.05, fixed=None):
    def inputs(*args):
        return replace(event["old_inputs"](*args), steps=steps, m_nu=light*1e-9, M_N=fixed)
    return inputs


def solve(dx, dm, steps, seed):
    e, m = endpoint*math.exp(dx),heavy*math.exp(dm)
    module.M_PL_GEV = e
    namespace["inputs"] = adapted(steps, fixed=m)
    fit = event["solve"](scalar,seed)
    y = float(fit[1])
    light = y*y*246.22**2/(2*m)*1e9
    assert .04 < light < .06
    natural = module.decode(adapted(steps,light)(scalar,*fit[:2]))
    residuals = [float(natural["state"][4]), float(natural["beta_lambda"])]
    assert max(map(abs,residuals)) < 1e-8 and abs(natural["M_N"]/m-1) < 1e-12
    return {"steps":steps,"log_cutoff_offset":dx,"log_mass_offset":dm,"endpoint_GeV":e,"mass_GeV":m,
            "portal":float(fit[0]),"yukawa":y,"light_eV":light,"residuals":residuals}


def logs(row):
    return np.log([row["portal"],row["light_eV"]])


center = solve(0.,0.,800,node["seed"])
seed = [center["portal"],center["yukawa"]]
h = .02
cutoff_pairs = {steps:[solve(sign*h,0.,steps,seed) for sign in (-1,1)] for steps in (400,800)}
mass_pair = [solve(0.,sign*h,800,seed) for sign in (-1,1)]
cutoff_columns = {steps:(logs(hi)-logs(lo))/(2*h) for steps,(lo,hi) in cutoff_pairs.items()}
mass_column = (logs(mass_pair[1])-logs(mass_pair[0]))/(2*h)
response = np.column_stack((cutoff_columns[800],mass_column))
# The directly observed quantities considered here are log portal and log heavy mass.
forward = np.array([response[0],[0.,1.]])
inverse = np.linalg.inv(forward)
test = solve(.01,0.,800,seed)
test_input = inverse@np.array([logs(test)[0]-logs(center)[0],0.])
test_light = float(response[1]@test_input)
print(json.dumps({"center":center,"columns":["log_cutoff","log_heavy_mass"],"response_rows":["log_portal","log_light_mass"],
                  "response":response.tolist(),"inverse_observables_portal_heavy":inverse.tolist(),
                  "cutoff_pairs":cutoff_pairs,"mass_pair":mass_pair,
                  "cutoff_column_step_shift":(cutoff_columns[800]-cutoff_columns[400]).tolist(),
                  "heldout":test,"heldout_inferred_cutoff_log_offset":float(test_input[0]),
                  "heldout_inferred_light_log_offset":test_light,
                  "heldout_actual_light_log_offset":float(logs(test)[1]-logs(center)[1]),
                  "illustrative_exact_heavy_log_cutoff_half_widths":{
                      str(p):abs(float(inverse[0,0]))*math.log1p(p) for p in (.001,.003)}},indent=2))
