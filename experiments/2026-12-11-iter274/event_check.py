"""Split the archived L11 RK grid at its exact threshold events."""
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
module = solver["SL"]
namespace = solver["f1f2"].__globals__
old_inputs, old_decode = namespace["inputs"], module.decode
scalar = 1e6


def event_decode(inp):
    ms = inp.M_S if inp.M_S else 1e40
    mn = inp.M_N if inp.M_N else (module.seesaw_mass(inp.y_N, inp.m_nu) if inp.y_N else 1e40)
    z = np.concatenate([module.match_at_mt(inp.m_t, inp.M_h, inp.alpha_s, inp.M_W),
                        [inp.kappa or 0.0, inp.lambda_S, inp.y_N or 0.0]])
    begin, end = 2*math.log(inp.m_t), 2*math.log(module.M_PL_GEV)
    ts, tn = 2*math.log(ms), 2*math.log(mn)
    active_events = [x for x in (ts,tn) if begin < x < end]
    nodes = sorted(set(np.linspace(begin, end, inp.steps+1)).union(active_events))
    for left, right in zip(nodes, nodes[1:]):
        if left == ts or (left == begin and ts < begin):
            z[4] += inp.vev_jump
        h = right-left
        # beta_full uses its time argument only to activate massive fields.
        # A segment midpoint fixes the appropriate limiting branch for all RK stages.
        t = left+h/2
        k1 = module.beta_full(z, t, ts, tn)
        k2 = module.beta_full(z+h*k1/2, t, ts, tn)
        k3 = module.beta_full(z+h*k2/2, t, ts, tn)
        k4 = module.beta_full(z+h*k3, t, ts, tn)
        z = z+h*(k1+2*k2+2*k3+k4)/6
    y2 = z[7]**2 if mn < module.M_PL_GEV else 0
    k2 = z[5]**2 if ms < module.M_PL_GEV else 0
    beta = 2*module.sm.beta(z[:5], 3)[4]+module.K*(k2/2-2*y2*y2+4*z[4]*y2)
    return {"state": z, "beta_lambda": beta, "M_S": ms, "M_N": mn}


def fixed_steps(steps):
    def inputs(*args):
        return replace(old_inputs(*args), steps=steps)
    return inputs


def solve(threshold, start):
    result = np.array(solver["f1f2"](threshold, start), dtype=float)
    assert np.isfinite(result).all() and max(abs(result[3:])) < 1e-8
    return result


results = []
for seed in source["rows"]:
    if seed["steps"] != 800:
        continue
    endpoint = seed["endpoint_GeV"]
    module.M_PL_GEV = endpoint
    module.decode = old_decode
    namespace["inputs"] = fixed_steps(800)
    archived = solve(scalar, seed["root"][:2])
    assert max(abs(archived[:3]/seed["root"][:3]-1)) < 1e-7
    h = 1e-4
    low, high = scalar*math.exp(-h), scalar*math.exp(h)
    archived_response = np.log(solve(high, archived[:2])[:3]/solve(low, archived[:2])[:3])/(2*h)
    module.decode = event_decode
    event = []
    for steps in (400, 800):
        namespace["inputs"] = fixed_steps(steps)
        center = solve(scalar, archived[:2])
        a = solve(low, center[:2])
        b = solve(high, center[:2])
        secant = np.log(b[:3]/a[:3])/(2*h)
        event.append({"steps": steps, "center": center.tolist(), "lower_root": a.tolist(),
                      "upper_root": b.tolist(), "response": secant.tolist(),
                      "center_relative_shift_from_archived": (center[:3]/archived[:3]-1).tolist()})
    convergence = (np.array(event[1]["center"][:3])/event[0]["center"][:3]-1).tolist()
    results.append({"endpoint_GeV": endpoint, "archived_center": archived.tolist(),
                    "archived_response": archived_response.tolist(), "events": event,
                    "event_center_800_vs_400_relative": convergence})
module.decode, namespace["inputs"] = old_decode, old_inputs
print(json.dumps({"scalar_GeV": scalar, "log_half_width": h,
                  "root_order": ["kappa", "yukawa", "heavy_mass", "lambda", "beta_lambda"],
                  "results": results}, indent=2))
