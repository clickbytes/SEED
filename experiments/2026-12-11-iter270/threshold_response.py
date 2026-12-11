"""Compare direct and implicit finite responses to the scalar-mass threshold."""
from dataclasses import replace
import json
import math
import runpy
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
source = json.loads((ROOT / "2026-12-11-iter267" / "output-conditioning.txt").read_text())
sibling = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Git/physics/THEORY-OF-OBJECTIVITY")
solver = runpy.run_path(str(sibling / "analysis" / "l11-tangency" / "run.py"))
namespace = solver["f1f2"].__globals__
old_inputs = namespace["inputs"]
scalar = 1e6


def fixed_steps(steps):
    def inputs(*args):
        return replace(old_inputs(*args), steps=steps)
    return inputs


def solve(threshold, start):
    result = np.array(solver["f1f2"](threshold, start), dtype=float)
    assert np.isfinite(result).all() and max(abs(result[3:])) < 1e-8
    return result


def residual(threshold, logs):
    result = solver["SL"].decode(namespace["inputs"](threshold, *np.exp(logs)))
    return np.array([result["state"][4], result["beta_lambda"]])


rows = []
for seed in source["rows"]:
    endpoint, steps = seed["endpoint_GeV"], seed["steps"]
    solver["SL"].M_PL_GEV = endpoint
    namespace["inputs"] = fixed_steps(steps)
    center = solve(scalar, seed["root"][:2])
    assert np.max(abs(center[:2]/seed["root"][:2]-1)) < 1e-7
    log_root = np.log(center[:2])
    h = 1e-4
    matrix = np.column_stack([(residual(scalar, log_root+axis)-residual(scalar, log_root-axis))/(2*h)
                              for axis in h*np.eye(2)])
    for width in (1e-4, .05):
        minus, plus = scalar*math.exp(-width), scalar*math.exp(width)
        change = residual(plus, log_root)-residual(minus, log_root)
        implicit = np.linalg.solve(matrix, -change/(2*width))
        lo, hi = solve(minus, center[:2]), solve(plus, center[:2])
        secant = np.log(hi[:3]/lo[:3])/(2*width)
        rows.append({"endpoint_GeV": endpoint, "steps": steps, "threshold_log_width": width,
                     "root": center.tolist(), "threshold_pair": [minus, plus],
                     "residual_jacobian": matrix.tolist(), "fixed_root_residual_change": change.tolist(),
                     "implicit_log_response_kappa_y_N": implicit.tolist(),
                     "refit_log_response_kappa_y_N_M_N": secant.tolist(),
                     "implicit_minus_refit": (implicit-secant[:2]).tolist()})
namespace["inputs"] = old_inputs
print(json.dumps({"scalar_GeV": scalar, "rows": rows}, indent=2))
