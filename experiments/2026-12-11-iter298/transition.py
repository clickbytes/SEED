"""Verify an interior-to-boundary transition bracket in the L11 minimum scan."""
from contextlib import redirect_stdout
import io
import json
import runpy
from pathlib import Path

from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter294" / "tangency.py"))
module, namespace, event = prior["module"], prior["namespace"], prior["event"]
minimum, scalar = prior["minimum"], prior["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter294" / "output-tangency.txt").read_text())


groups = []
for archived in saved["groups"]:
    endpoint = archived["endpoint_GeV"]
    k_center, y_center = archived["grids"][-1]["endpoint_root"][:2]
    module.M_PL_GEV = endpoint
    results = []
    for steps, offsets in [(800,(-.002,-.0005,.0005,.002)),(400,(-.0005,.0005))]:
        namespace["inputs"] = event["fixed_steps"](steps)
        for offset in offsets:
            yukawa = y_center+offset
            def f(kappa):
                return minimum(namespace["inputs"](scalar,kappa,yukawa))[0]
            kappa = brentq(f,k_center-.002,k_center+.002,xtol=1e-10)
            lam, scale, beta, raw_position, mass = minimum(namespace["inputs"](scalar,kappa,yukawa))
            frac = scale/endpoint
            interior = raw_position == "interior" and frac < 1-1e-6
            endpoint_touch = abs(frac-1) <= 1e-6 and beta < 0
            classification = "interior" if interior else ("boundary" if endpoint_touch else "undecided")
            assert abs(lam) < 1e-8
            results.append({"steps":steps,"offset":offset,"y_N":yukawa,"kappa":kappa,"lambda_min":lam,
                            "minimum_scale_GeV":scale,"fraction_of_endpoint":frac,"beta_at_min":beta,
                            "location":classification,"raw_location":raw_position,"heavy_mass_GeV":mass})
    ranges = {}
    for steps in (400,800):
        subset = [r for r in results if r["steps"] == steps]
        interior = [r["y_N"] for r in subset if r["location"] == "interior"]
        boundary = [r["y_N"] for r in subset if r["location"] == "boundary"]
        ranges[steps] = [max(interior),min(boundary)] if interior and boundary else None
    groups.append({"endpoint_GeV":endpoint,"simultaneous_yukawa":y_center,"bracket_by_steps":ranges,"roots":results})
print(json.dumps({"scalar_GeV":scalar,"groups":groups},indent=2))
