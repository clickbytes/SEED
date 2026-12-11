import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p = runpy.run_path(str(root / "2026-12-11-iter271/atmospheric_scan.py"))
c = runpy.run_path(str(root / "2026-12-11-iter289/charged_curve.py"))
prior = c["read"](302, "output-fixed-phase.json")
warm = next(row["trials"] for row in prior if row["target"]["r"] == .0297)
starts = c["starts120"] + c["starts102"]
if "archived_warm" in globals():
    warm = archived_warm
    starts = [start for start, w in zip(starts, warm, strict=True) if w["verified"]]
    warm = [w for w in warm if w["verified"]]
tables = list(p["tab"].values())
lo = max(t["intervals_3sigma"]["T13"][0] for t in tables)
hi = min(t["intervals_3sigma"]["T13"][1] for t in tables)
rows = []
r = .0297
for reactor in globals().get("reactor_points", np.linspace(lo, hi, 5)):
    p["difference"].__globals__["reactor"] = reactor
    p["mass"].__globals__["reactor"] = reactor
    for fun in (c["solve"], c["desired"]):
        fun.__globals__["reactor"] = reactor
    xs = np.linspace(.435, .463, 83)
    ys = [p["difference"](r, x) for x in xs]
    row = {"reactor_sin2": float(reactor), "crossings": []}
    for x, y, fx, fy in zip(xs[:-1], xs[1:], ys[:-1], ys[1:]):
        if not np.isfinite(fx*fy) or fx*fy >= 0:
            continue
        atm = brentq(lambda a: p["difference"](r, a), x, y, xtol=1e-14)
        m, n = p["evaluate"](r, atm)
        assert abs(m-n) < 1e-10
        dm31 = .002514*(3/m)**2
        sol = p["solar_angle"](255)
        kin = dict(r=r, delta_deg=255., solar_sin2=sol, atmospheric_eV2=dm31, solar_eV2=r*dm31)
        c["solve"].__globals__["atm"] = atm
        trials = [c["solve"](kin, start, w["unit"]) for start, w in zip(starts, warm, strict=True)]
        best = {a: min((q for q in trials if q["alignment"] == a), key=lambda q:(not q["verified"],q["loss"]))
                for a in (102,120)}
        coords = dict(T12=sol, T13=reactor, T23=atm, DCP=255., DMA=1000*dm31)
        marginal = {key: all(t["intervals_3sigma"][k][0] <= val <= t["intervals_3sigma"][k][1]
                             for k, val in coords.items()) for key,t in p["tab"].items()}
        row["crossings"].append(dict(target=kin, atmospheric_sin2=atm, best=best, trials=trials,
            pair=all(q["verified"] for q in best.values()), marginal_3sigma=marginal,
            juno_1error=.0000738 <= r*dm31 <= .0000762))
    rows.append(row)
print(json.dumps(rows,indent=2))
