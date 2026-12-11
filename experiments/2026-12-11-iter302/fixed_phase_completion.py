"""Replay the 289 solver at the two fixed-phase 271 crossing coordinates."""
import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def file(iteration, name):
    return ROOT / f"2026-12-11-iter{iteration}" / name


solver = runpy.run_path(str(file(289, "charged_curve.py")))
solve = solver["solve"]
prior = json.loads(file(289, "output-charged-curve.txt").read_text(encoding="utf-8-sig"))
warm = next(row["trials"] for row in prior["rows"] if row["r"] == .0297)
starts = solver["starts120"] + solver["starts102"]
points = [json.loads(line) for line in file(271, "output-atmospheric.txt").read_text(encoding="utf-8-sig").splitlines()]
with contextlib.redirect_stdout(StringIO()):
    crossing = runpy.run_path(str(file(271, "atmospheric_scan.py")))
xs = crossing["xs"]
r = .0294
difference = crossing["difference"]
brackets = [(a, b) for a, b in zip(xs[:-1], xs[1:]) if difference(r, a)*difference(r, b) < 0]
assert len(brackets) == 1
a = crossing["brentq"](lambda a: difference(r, a), *brackets[0])
m, n = crossing["evaluate"](r, a)
assert abs(m-n) < 1e-10
scale = .002514*(3/m)**2
coords = dict(T12=crossing["solar_angle"](255), T13=crossing["reactor"], T23=a, DCP=255., DMA=1000*scale)
marginals = {name: {k: row["intervals_3sigma"][k][0] <= val <= row["intervals_3sigma"][k][1]
                    for k, val in coords.items()} for name, row in crossing["tab"].items()}
points.append({"r": r, "roots": [{"coords": coords, "solar_eV2": r*scale, "marginal_3sigma": marginals}]})
out = []
for point in (p for p in points if p["r"] in (.029, .0294, .0297)):
    root = point["roots"][0]
    assert all(all(row.values()) for row in root["marginal_3sigma"].values())
    target = root["coords"]
    solve.__globals__["atm"] = target["T23"]
    solve.__globals__["reactor"] = target["T13"]
    kin = {"r": point["r"], "delta_deg": target["DCP"], "solar_sin2": target["T12"],
           "atmospheric_eV2": target["DMA"]/1000, "solar_eV2": root["solar_eV2"]}
    trials = []
    for i, start in enumerate(starts):
        matching = warm[i] if i < len(warm) and all(warm[i][key] == start[key]
                   for key in ("alignment", "operator", "signs", "orientation")) else None
        trials.append(solve(kin, start, matching["unit"] if matching else None))
    best = {str(a): min((x for x in trials if x["alignment"] == a), key=lambda x: (not x["verified"], x["loss"]))
            for a in (102, 120)}
    out.append({"target": kin, "atmospheric_sin2": target["T23"], "reactor_sin2": target["T13"],
                "pair": all(x["verified"] for x in best.values()), "best": best, "trials": trials})
path = HERE / "output-fixed-phase.json"
path.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
print(path)
