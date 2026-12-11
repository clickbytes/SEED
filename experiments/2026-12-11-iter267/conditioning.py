"""Numerical conditioning of the two L11 residual equations."""
from dataclasses import replace
import json
import math
import runpy
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
source = json.loads((ROOT / "2026-12-11-iter259" / "output-rg.txt").read_text())
sibling = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Git/physics/THEORY-OF-OBJECTIVITY")
solver = runpy.run_path(str(sibling / "analysis" / "l11-tangency" / "run.py"))
namespace = solver["f1f2"].__globals__
old_inputs = namespace["inputs"]
selected = sorted((r for r in source["intermediate"] if r["scalar_GeV"] == 1e6),
                  key=lambda r: r["endpoint_GeV"])[1::2]
scale = np.array([1e-3, 1e-5])
scalar = 1e6


def fixed_steps(steps):
    def inputs(*args):
        return replace(old_inputs(*args), steps=steps)
    return inputs


def solve(endpoint, start):
    solver["SL"].M_PL_GEV = endpoint
    result = np.array(solver["f1f2"](scalar, start), dtype=float)
    assert np.isfinite(result).all() and max(abs(result[3:])) < 1e-8
    return result


def residual(endpoint, logs):
    solver["SL"].M_PL_GEV = endpoint
    result = solver["SL"].decode(namespace["inputs"](scalar, *np.exp(logs)))
    return np.array([result["state"][4], result["beta_lambda"]])


rows = []
for saved in selected:
    endpoint = saved["endpoint_GeV"]
    for steps in (800, 1600):
        namespace["inputs"] = fixed_steps(steps)
        fitted = solve(endpoint, (saved["kappa"], saved["yukawa"]))
        log_root = np.log(fitted[:2])
        spacing = 1e-4
        hi = solve(endpoint*math.exp(spacing), fitted[:2])
        lo = solve(endpoint*math.exp(-spacing), fitted[:2])
        secant = np.log(hi[:2]/lo[:2])/(2*spacing)
        diagnostics = []
        for spacing in (1e-4, 5e-5):
            derivatives = [(residual(endpoint, log_root+axis)-residual(endpoint, log_root-axis))/(2*spacing)
                           for axis in spacing*np.eye(2)]
            matrix = np.column_stack(derivatives)
            endpoint_diff = (residual(endpoint*math.exp(spacing), log_root)-
                             residual(endpoint*math.exp(-spacing), log_root))/(2*spacing)
            response = np.linalg.solve(matrix, -endpoint_diff)
            normalized = matrix/scale[:,None]
            row_norm = matrix/np.linalg.norm(matrix,axis=1)[:,None]
            diagnostics.append({"spacing": spacing, "raw_jacobian": matrix.tolist(),
                                "scaled_condition_2norm": float(np.linalg.cond(normalized)),
                                "row_normalized_condition_2norm": float(np.linalg.cond(row_norm)),
                                "endpoint_derivative": endpoint_diff.tolist(),
                                "implicit_root_log_response": response.tolist(),
                                "implicit_heavy_mass_log_response": float(2*response[1]),
                                "response_minus_same_grid_refit_secant": (response-secant).tolist()})
        rows.append({"endpoint_GeV": endpoint, "steps": steps, "root": fitted.tolist(),
                     "refit_log_root_secant": secant.tolist(), "diagnostics": diagnostics})
namespace["inputs"] = old_inputs
print(json.dumps({"equation_scale_lambda_beta": scale.tolist(), "rows": rows}, indent=2))
