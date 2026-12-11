"""Compute quarter-node roots and finite log slopes on the lower L11 segment."""
from dataclasses import replace
import json
import math
import runpy
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
source = json.loads((ROOT / "2026-12-11-iter259" / "output-rg.txt").read_text())
sibling = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Git/physics/THEORY-OF-OBJECTIVITY")
solver = runpy.run_path(str(sibling / "analysis" / "l11-tangency" / "run.py"))
namespace = solver["f1f2"].__globals__
old_inputs = namespace["inputs"]
saved = sorted((r for r in source["intermediate"] if r["scalar_GeV"] == 1e6),
               key=lambda r: r["endpoint_GeV"])[:3]
lo, hi = saved[0]["endpoint_GeV"], saved[2]["endpoint_GeV"]
fields = ("kappa", "yukawa", "heavy_mass_GeV")


def fixed_steps(steps):
    def inputs(*args):
        return replace(old_inputs(*args), steps=steps)
    return inputs


grids = {}
for steps in (800, 1600):
    namespace["inputs"] = fixed_steps(steps)
    nodes = []
    for cell in range(5):
        fraction = cell/4
        endpoint = lo*math.exp(fraction*math.log(hi/lo))
        if cell % 2 == 0:
            baseline = saved[cell//2]
            endpoint = baseline["endpoint_GeV"]
            start = [baseline[f] for f in fields[:2]]
        else:
            left, right = saved[cell//2:cell//2+2]
            start = [math.sqrt(left[f]*right[f]) for f in fields[:2]]
        solver["SL"].M_PL_GEV = endpoint
        t0 = time.perf_counter()
        k, y, mass, lam, beta = map(float, solver["f1f2"](1e6, start))
        row = dict(zip(fields, (k,y,mass)))
        assert all(map(math.isfinite, (k,y,mass,lam,beta))) and max(abs(lam),abs(beta)) < 1e-8
        if steps == 800 and cell % 2 == 0:
            assert max(abs(row[f]/baseline[f]-1) for f in fields) < 1e-7
        nodes.append(row | {"fraction": fraction, "endpoint_GeV": endpoint,
                            "lambda_end": lam, "beta_end": beta, "seconds": time.perf_counter()-t0})
    slopes = [{f: math.log(b[f]/a[f])/math.log(b["endpoint_GeV"]/a["endpoint_GeV"]) for f in fields}
              for a,b in zip(nodes,nodes[1:])]
    grids[steps] = {"nodes": nodes, "adjacent_log_slopes": slopes}
namespace["inputs"] = old_inputs
max_node_change = {f: max(abs(b[f]/a[f]-1) for a,b in zip(grids[800]["nodes"],grids[1600]["nodes"])) for f in fields}
max_slope_change = {f: max(abs(b[f]-a[f]) for a,b in
                           zip(grids[800]["adjacent_log_slopes"],grids[1600]["adjacent_log_slopes"])) for f in fields}
print(json.dumps({"grids": grids, "max_step_relative_node_change": max_node_change,
                  "max_step_absolute_slope_change": max_slope_change}, indent=2))
