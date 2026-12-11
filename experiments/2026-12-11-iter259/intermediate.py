"""Reproduce the recorded endpoints and solve new L11 RG roots."""
import json
import math
import runpy
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
source = json.loads((ROOT / "2026-12-11-iter240" / "output-l11.txt").read_text())
sibling = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/Git/physics/THEORY-OF-OBJECTIVITY")
solver_path = sibling / "analysis" / "l11-tangency" / "run.py"
solver = runpy.run_path(str(solver_path))
endpoint_values = sorted(solver["END_SCALES"].values())
scalars = sorted({row["scalar_mass_GeV"] for row in source["brackets"]})
reported = {
    (row["scalar_mass_GeV"], min(endpoint_values, key=lambda end: abs(end-row["endpoint_GeV"]))):
    [row["root_kappa"], row["root_yukawa"], row["root_mass_GeV"]]
    for row in source["brackets"]
}


def solve(scalar, endpoint, start):
    before = time.perf_counter()
    solver["SL"].M_PL_GEV = endpoint
    result = list(map(float, solver["f1f2"](scalar, start[:2])))
    elapsed = time.perf_counter()-before
    assert all(map(math.isfinite, result)) and max(map(abs, result[3:])) < 1e-8
    return {"scalar_GeV": scalar, "endpoint_GeV": endpoint, "start": start[:2],
            "kappa": result[0], "yukawa": result[1], "heavy_mass_GeV": result[2],
            "lambda": result[3], "beta_lambda": result[4], "seconds": elapsed}


def log_interpolation(scalar, endpoint):
    lower, upper = next((a, b) for a, b in zip(endpoint_values, endpoint_values[1:]) if a <= endpoint <= b)
    tx = math.log(endpoint/lower)/math.log(upper/lower)
    ty = math.log(scalar/scalars[0])/math.log(scalars[1]/scalars[0])
    corners = [reported[scalars[0], lower], reported[scalars[0], upper],
               reported[scalars[1], lower], reported[scalars[1], upper]]
    weights = [(1-tx)*(1-ty), tx*(1-ty), (1-tx)*ty, tx*ty]
    return [math.exp(sum(w*math.log(v) for w, v in zip(weights, column))) for column in zip(*corners)]


fields = ("kappa", "yukawa", "heavy_mass_GeV")
controls = []
# Run the published starts before intermediate fits.
for (scalar, end), row in sorted(reported.items()):
    result = solve(scalar, end, (0.0695, .27) if scalar == 1e9 else (.061, .27))
    result["difference_from_printed"] = [result[f]-v for f, v in zip(fields, row)]
    result["within_printed_rounding"] = all(abs(delta) <= tol for delta, tol in
                                           zip(result["difference_from_printed"], (.00005, .00005, 5e9)))
    controls.append(result)
assert all(row["within_printed_rounding"] for row in controls), controls
middle_scalar = math.sqrt(scalars[0]*scalars[1])
middle_ends = [math.sqrt(a*b) for a, b in zip(endpoint_values, endpoint_values[1:])]
intermediate = []
for scalar, endpoints in [(scalars[0], middle_ends),
                          (middle_scalar, sorted(endpoint_values+middle_ends)),
                          (scalars[1], middle_ends)]:
    for end in endpoints:
        baseline = log_interpolation(scalar, end)
        result = solve(scalar, end, baseline)
        result["log_interpolants"] = baseline
        result["relative_RG_minus_interpolation_percent"] = [100*(result[f]/v-1) for f, v in zip(fields, baseline)]
        intermediate.append(result)

center = next(row for row in intermediate if row["scalar_GeV"] == middle_scalar
              and row["endpoint_GeV"] == endpoint_values[1])
_, nearest_end = min(reported, key=lambda item: (abs(math.log(item[1]/center["endpoint_GeV"])),
                                                 abs(math.log(item[0]/middle_scalar))))
alternate = solve(middle_scalar, center["endpoint_GeV"], reported[scalars[0], nearest_end])
assert max(abs(alternate[f]/center[f]-1) for f in fields) < 1e-7
print(json.dumps({"solver": "THEORY-OF-OBJECTIVITY/analysis/l11-tangency/run.py",
                  "controls": controls, "intermediate": intermediate, "center_alt_start": alternate}, indent=2))
