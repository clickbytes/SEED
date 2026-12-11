"""Re-evaluate the archived five nodes with exact threshold matching."""
from contextlib import redirect_stdout
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
event_script = ROOT / "2026-12-11-iter274" / "event_check.py"
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(event_script))
source = json.loads((ROOT / "2026-12-11-iter265" / "output-nodes.txt").read_text())["grids"]["1600"]
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
fields = ("kappa", "yukawa", "heavy_mass_GeV")


def residual(endpoint, logs):
    module.M_PL_GEV = endpoint
    result = module.decode(namespace["inputs"](scalar, *np.exp(logs)))
    return np.array([result["state"][4], result["beta_lambda"]])


grids = {}
for steps in (400, 800):
    namespace["inputs"] = event["fixed_steps"](steps)
    nodes = []
    for archived in source["nodes"]:
        endpoint = archived["endpoint_GeV"]
        module.M_PL_GEV = endpoint
        root = event["solve"](scalar, [archived[f] for f in fields[:2]])
        row = dict(zip(fields, map(float, root[:3])))
        nodes.append(row | {"fraction": archived["fraction"], "endpoint_GeV": endpoint,
                            "lambda_end": float(root[3]), "beta_end": float(root[4])})
    slopes = [{f: math.log(b[f]/a[f])/math.log(b["endpoint_GeV"]/a["endpoint_GeV"]) for f in fields}
              for a,b in zip(nodes,nodes[1:])]
    grids[steps] = {"nodes": nodes, "adjacent_log_slopes": slopes}

center = grids[800]["nodes"][2]
h, endpoint = 1e-4, center["endpoint_GeV"]
logs = np.log([center[f] for f in fields[:2]])
jac = np.column_stack([(residual(endpoint,logs+axis)-residual(endpoint,logs-axis))/(2*h)
                       for axis in h*np.eye(2)])
dx = (residual(endpoint*math.exp(h),logs)-residual(endpoint*math.exp(-h),logs))/(2*h)
implicit = np.linalg.solve(jac,-dx)
roots = []
for side in (-1,1):
    module.M_PL_GEV = endpoint*math.exp(side*h)
    roots.append(event["solve"](scalar,np.exp(logs)))
refit = np.log(roots[1][:3]/roots[0][:3])/(2*h)
step_change = {f: max(abs(b[f]-a[f]) for a,b in zip(grids[400]["adjacent_log_slopes"],
                                                  grids[800]["adjacent_log_slopes"])) for f in fields}
archived_change = {f: max(abs(b[f]-a[f]) for a,b in zip(source["adjacent_log_slopes"],
                                                      grids[800]["adjacent_log_slopes"])) for f in fields}
print(json.dumps({"grids":grids,"maximum_step_slope_difference":step_change,
                  "maximum_archived_slope_difference":archived_change,
                  "central_implicit_response":implicit.tolist(),"central_refit_response":refit.tolist(),
                  "central_error":(implicit-refit[:2]).tolist()},indent=2))
