"""Use event-localized segments for a tangency search at fixed Yukawa."""
from contextlib import redirect_stdout
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter285" / "output-light-mass.txt").read_text())


def interior_minimum(left_value, right_value, left_slope, right_slope, h):
    a = 2*(left_value-right_value)+h*(left_slope+right_slope)
    b = 3*(right_value-left_value)-h*(2*left_slope+right_slope)
    c = h*left_slope
    disc = b*b-3*a*c
    if disc <= 0 or a == 0:
        fraction = -c/(2*b) if a == 0 and b > 0 else -1
    else:
        # This quadratic root has positive second derivative (local minimum).
        numerator = b+math.sqrt(disc)
        fraction = -c/numerator if b > 0 and numerator else (-b+math.sqrt(disc))/(3*a)
    if 0 < fraction < 1:
        return left_value+fraction*(c+fraction*(b+fraction*a)), fraction
    return math.inf, 0


def minimum(inp):
    mn = module.seesaw_mass(inp.y_N, inp.m_nu)
    z = np.concatenate([module.match_at_mt(inp.m_t, inp.M_h, inp.alpha_s, inp.M_W),
                        [inp.kappa, inp.lambda_S, inp.y_N]])
    begin, end = 2*math.log(inp.m_t), 2*math.log(module.M_PL_GEV)
    ts, tn = 2*math.log(inp.M_S), 2*math.log(mn)
    nodes = sorted(set(np.linspace(begin, end, inp.steps+1)).union(x for x in (ts,tn) if begin < x < end))
    best = (math.inf, begin, 0., "start")
    for left,right in zip(nodes,nodes[1:]):
        if left == ts or (left == begin and ts < begin):
            z[4] += inp.vev_jump
        h = right-left
        t = left+h/2
        k1 = module.beta_full(z,t,ts,tn)
        k2 = module.beta_full(z+h*k1/2,t,ts,tn)
        k3 = module.beta_full(z+h*k2/2,t,ts,tn)
        k4 = module.beta_full(z+h*k3,t,ts,tn)
        nxt = z+h*(k1+2*k2+2*k3+k4)/6
        d_right = module.beta_full(nxt,t,ts,tn)[4]
        value, fraction = interior_minimum(z[4],nxt[4],k1[4],d_right,h)
        points = [(z[4],left,2*k1[4],"threshold" if left in (ts,tn) else "node"),
                  (nxt[4],right,2*d_right,"end" if right == end else ("threshold" if right in (ts,tn) else "node")),
                  (value,left+h*fraction,0.,"interior")]
        best = min((best,*points),key=lambda p:p[0])
        z = nxt
    return float(best[0]), math.exp(best[1]/2), float(best[2]), best[3], mn


groups = []
for archived in (saved["groups"][0],saved["groups"][-1]):
    endpoint = archived["endpoint_GeV"]
    module.M_PL_GEV = endpoint
    start = archived["rows"][1]["root"][:2]
    grids = []
    for steps in (400,800):
        namespace["inputs"] = event["fixed_steps"](steps)
        root = event["solve"](scalar,start)
        endpoint_minimum = minimum(namespace["inputs"](scalar,*root[:2]))
        tangencies = []
        for yukawa in (.10,.20,.27):
            def f(kappa):
                return minimum(namespace["inputs"](scalar,kappa,yukawa))[0]
            kappa = brentq(f,root[0]-.02,root[0]+.02,xtol=1e-10)
            value, scale, beta, kind, mass = minimum(namespace["inputs"](scalar,kappa,yukawa))
            assert abs(value) < 1e-8
            tangencies.append({"y_N":yukawa,"kappa":kappa,"lambda_min":value,"minimum_scale_GeV":scale,
                               "beta_at_min":beta,"location":kind,"heavy_mass_GeV":mass})
        grids.append({"steps":steps,"endpoint_root":root.tolist(),"endpoint_root_minimum":endpoint_minimum,
                      "tangencies":tangencies})
    groups.append({"endpoint_GeV":endpoint,"grids":grids})
print(json.dumps({"scalar_GeV":scalar,"groups":groups},indent=2))
