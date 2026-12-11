"""Check finite log-response determinants with printed-root rounding intervals."""
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
prior = ROOT / "2026-12-11-iter240"
source = json.loads((prior / "output-l11.txt").read_text())
assert sha256((prior / "l11-source.txt").read_bytes()).hexdigest() == source["source_sha256"]
roots = {(r["scalar_mass_GeV"], r["endpoint_GeV"]): r for r in source["brackets"]}
assert len(roots) == 6
scalars = sorted({key[0] for key in roots})
ends = sorted({key[1] for key in roots})
fields = ("root_kappa", "root_yukawa")
rounding = .00005


def slope(start, stop, field, dx):
    a, b = start[field], stop[field]
    return (math.log(b/a)/dx,
            (math.log((b-rounding)/(a+rounding))/dx, math.log((b+rounding)/(a-rounding))/dx))


def multiply(first, second):
    possibilities = [a*b for a, b in product(first, second)]
    return min(possibilities), max(possibilities)


results = []
for lo, hi in zip(ends, ends[1:]):
    for mass_edge, endpoint_edge in product(scalars, (lo, hi)):
        e = [slope(roots[mass_edge, lo], roots[mass_edge, hi], f, math.log(hi/lo)) for f in fields]
        m = [slope(roots[scalars[0], endpoint_edge], roots[scalars[1], endpoint_edge], f,
                   math.log(scalars[1]/scalars[0])) for f in fields]
        diagonal = multiply(e[0][1], m[1][1])
        off_diagonal = multiply(m[0][1], e[1][1])
        interval = diagonal[0]-off_diagonal[1], diagonal[1]-off_diagonal[0]
        determinant = e[0][0]*m[1][0]-m[0][0]*e[1][0]
        assert interval[0] <= determinant <= interval[1] < 0
        results.append({"endpoint_range_GeV": [lo, hi], "endpoint_secant_fixed_scalar_GeV": mass_edge,
                        "scalar_secant_fixed_endpoint_GeV": endpoint_edge,
                        "slope_endpoint": e, "slope_scalar": m, "determinant": determinant,
                        "determinant_rounding_interval": interval})
print(json.dumps({"input_order": ["log_endpoint", "log_scalar_mass"], "output_order": ["log_kappa", "log_yN"],
                  "rounding_half_unit": rounding, "secant_count": len(results), "rows": results,
                  "determinant_interval_hull": [min(r["determinant_rounding_interval"][0] for r in results),
                                                max(r["determinant_rounding_interval"][1] for r in results)]},
                 indent=2))
