"""Event-aware RG interpolation holdouts at preset lower-region coordinates."""
from contextlib import redirect_stdout
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator, RegularGridInterpolator


ROOT = Path(__file__).resolve().parents[1]
event_script = ROOT / "2026-12-11-iter274" / "event_check.py"
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(event_script))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
namespace["inputs"] = event["fixed_steps"](800)
raw = json.loads((ROOT / "2026-12-11-iter240" / "output-l11.txt").read_text())
scalar_bounds = (1000., 1e9)
endpoint_bounds = (2.43e18, 1.22e19/math.sqrt(2))
sgrid, egrid = np.linspace(0, 1, 3), np.linspace(0, 1, 5)
fields = ("root_kappa", "root_yukawa", "root_mass_GeV")
holdouts = [(0.20, 0.125), (0.45, 0.375), (0.80, 0.875)]
reference = {(r["scalar_mass_GeV"], r["endpoint_GeV"]): np.array([r[f] for f in fields])
             for r in raw["brackets"]}


def interpolate(bounds, fraction):
    a, b = bounds
    return a*math.exp(fraction*math.log(b/a))


def solve(s, e, seed):
    scalar, endpoint = interpolate(scalar_bounds, s), interpolate(endpoint_bounds, e)
    module.M_PL_GEV = endpoint
    fit = event["solve"](scalar, seed[:2])
    return fit


knots = np.empty((3, 5, 5))
for i, s in enumerate(sgrid):
    for j, e in enumerate(egrid):
        seed = [0.057 + .012*s, 0.175 + .086*e] if j == 0 else knots[i,j-1,:2]
        knots[i,j] = solve(s, e, seed)

log_knots = np.log(knots[...,:3])
coarse = RegularGridInterpolator(([0,1],[0,1]), log_knots[::2,::4])
fine = RegularGridInterpolator((sgrid,egrid), log_knots)
rows = []
for s,e in holdouts:
    pchip_e = PchipInterpolator(egrid, log_knots, axis=1)(e)
    alternatives = {"four_corner": np.exp(coarse([(s,e)])[0]),
                    "fine_bilinear": np.exp(fine([(s,e)])[0]),
                    "pchip": np.exp(PchipInterpolator(sgrid, pchip_e, axis=0)(s))}
    truth = solve(s,e,alternatives["fine_bilinear"])
    contacts = [(key, float(max(abs(value[:2]-truth[:2])/(value[:2]+truth[:2]))))
                for key,value in reference.items()]
    nearest_key, nearest_width = min(contacts,key=lambda row:row[1])
    rows.append({"log_fractions": [s,e], "true_rg": truth.tolist(),
                 "relative_error_percent": {name:(100*(predict/truth[:3]-1)).tolist()
                                            for name,predict in alternatives.items()},
                 "nearest_original_key": nearest_key,"contact_width_percent": 100*nearest_width})
print(json.dumps({"scalar_log_knots": sgrid.tolist(),"endpoint_log_knots": egrid.tolist(),
                  "values_and_residuals_at_knots": knots.tolist(),"holdouts":rows},indent=2))
