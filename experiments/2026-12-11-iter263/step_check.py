"""Reproduce L11 intermediate roots across three RK step counts."""
from dataclasses import replace
import json
import math
import runpy
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
source = json.loads((ROOT / "2026-12-11-iter259" / "output-rg.txt").read_text())
sibling = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Git/physics/THEORY-OF-OBJECTIVITY")
solver_path = sibling / "analysis" / "l11-tangency" / "run.py"
solver = runpy.run_path(str(solver_path))
namespace = solver["f1f2"].__globals__
old_inputs = namespace["inputs"]
selected = sorted((r for r in source["intermediate"] if r["scalar_GeV"] == 1e6),
                  key=lambda r: r["endpoint_GeV"])[1:3]
fields = ("kappa", "yukawa", "heavy_mass_GeV")


def fixed_steps(steps):
    def inputs(*args):
        return replace(old_inputs(*args), steps=steps)
    return inputs


groups = []
for saved in selected:
    scalar, endpoint = saved["scalar_GeV"], saved["endpoint_GeV"]
    solver["SL"].M_PL_GEV = endpoint
    results = []
    for steps in (800, 1600, 3200):
        start = time.perf_counter()
        namespace["inputs"] = fixed_steps(steps)
        k, y, mass, lam, beta = map(float, solver["f1f2"](scalar, (saved["kappa"], saved["yukawa"])))
        minimum, location, where, minimum_beta, traj_mass = solver["minimum"](namespace["inputs"](scalar, k, y))
        assert all(map(math.isfinite, (k,y,mass,lam,beta,minimum,location,minimum_beta,traj_mass)))
        assert max(abs(lam), abs(beta)) < 1e-8
        assert abs(traj_mass/mass-1) < 1e-12
        results.append({"steps": steps, "kappa": k, "yukawa": y, "heavy_mass_GeV": mass,
                        "lambda_end": lam, "beta_end": beta, "lambda_minimum": float(minimum),
                        "minimum_scale_GeV": float(location), "minimum_location": where,
                        "beta_near_minimum": float(minimum_beta),
                        "minimum_scale_over_end": float(location/endpoint),
                        "seconds": time.perf_counter()-start})
    assert max(abs(results[0][field]/saved[field]-1) for field in fields) < 1e-7
    spread = {f: 100*(max(row[f] for row in results)/min(row[f] for row in results)-1) for f in fields}
    interpolation = dict(zip(fields, saved["relative_RG_minus_interpolation_percent"]))
    groups.append({"scalar_GeV": scalar, "endpoint_GeV": endpoint, "results": results,
                   "step_relative_spread_percent": spread, "interpolation_residual_percent": interpolation,
                   "absolute_interpolation_residual_over_observed_spread":
                       {f: abs(interpolation[f])/spread[f] if spread[f] else None for f in fields}})
namespace["inputs"] = old_inputs
print(json.dumps({"solver": "THEORY-OF-OBJECTIVITY/analysis/l11-tangency/run.py", "groups": groups}, indent=2))
