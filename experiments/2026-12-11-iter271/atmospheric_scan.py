import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    prior = runpy.run_path(str(root / "2026-12-11-iter277/reflection.py"))
tab = json.loads((root / "2026-12-11-iter258/nufit61_provenance.json")
                 .read_text(encoding="utf-8-sig"))["normal_ordering_table"]
mass = prior["masses"]
reactor = prior["reactor"]
delta = 255.


def solar_angle(phase):
    a = mass.__globals__["atm"]
    b = (1-a)*reactor
    c = np.cos(np.deg2rad(phase))
    return brentq(lambda s: s*a+(1-s)*b-2*np.sqrt(s*(1-s)*a*b)*c-1/6, 0, 1)


mass.__globals__["solar_angle"] = solar_angle


def evaluate(r, a):
    mass.__globals__["atm"] = a
    return mass(r, delta, 0)[1], mass(r, delta, 1)[-1]


def difference(r, a):
    S = r*5/6 + (1-r)*(1-a)*(1-reactor)
    c, k = 1+r-S, 5*r/36
    for l3 in (4/(c+np.sqrt(c*c-8*k)), 2/S):
        eps = l3*np.sqrt(r)/6
        if abs(((1+r)*l3-4-25*eps*eps)/(8*eps)) > 1:
            return np.nan
    m, n = evaluate(r, a)
    return m-n


lo = max(t["intervals_3sigma"]["T23"][0] for t in tab.values())
hi = min(t["intervals_3sigma"]["T23"][1] for t in tab.values())
xs = np.linspace(lo, hi, 161)
for r in (.0290, .0297, .0308):
    ys = [difference(r, x) for x in xs]
    roots = []
    for x, y, fx, fy in zip(xs[:-1], xs[1:], ys[:-1], ys[1:]):
        if not np.isfinite(fx*fy) or fx*fy >= 0:
            continue
        atm = brentq(lambda a: difference(r, a), x, y)
        m, n = evaluate(r, atm)
        assert abs(m-n) < 1e-10
        sol = solar_angle(delta)
        dm31 = .002514*(3/m)**2
        dm21 = r*dm31
        coords = dict(T12=sol, T13=reactor, T23=atm, DCP=delta, DMA=1000*dm31)
        marginal = {key: {k: t["intervals_3sigma"][k][0] <= val <= t["intervals_3sigma"][k][1]
                          for k, val in coords.items()} for key, t in tab.items()}
        roots.append({"coords": coords, "solar_eV2": dm21, "juno_1error": .0000738 <= dm21 <= .0000762,
                      "marginal_3sigma": marginal, "baseline_mee_meV": m})
    print(json.dumps({"r": r, "physical_grid_count": int(np.isfinite(ys).sum()),
                      "difference_range_meV": [float(np.nanmin(ys)), float(np.nanmax(ys))],
                      "roots": roots}))
