"""Compare L11 endpoint and scalar threshold sensitivity using rounded intervals."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
prior = ROOT / "2026-12-11-iter240"
source = json.loads((prior / "output-l11.txt").read_text())
assert sha256((prior / "l11-source.txt").read_bytes()).hexdigest() == source["source_sha256"]
roots = {(r["scalar_mass_GeV"], r["endpoint_GeV"]): r for r in source["brackets"]}
assert len(roots) == 6
scalars = sorted({key[0] for key in roots})
ends = sorted({key[1] for key in roots})
rounding = .00005


def rounded(x):
    return x-rounding, x+rounding


def changes(first, second, field):
    a, b = first[field], second[field]
    alo, ahi = rounded(a)
    blo, bhi = rounded(b)
    return {"relative_change_percent": 100*(b/a-1),
            "relative_change_interval_percent": [100*(blo/ahi-1), 100*(bhi/alo-1)]}


def bands(field):
    result = {}
    for mass in scalars:
        values = [roots[mass, e][field] for e in ends]
        result[f"{mass:g}"] = [min(values)-rounding, max(values)+rounding]
    lo, hi = [result[f"{mass:g}"] for mass in scalars]
    return {"scalar_family_bounding_intervals": result, "gap_high_minus_low": hi[0]-lo[1],
            "hulls_overlap": hi[0] <= lo[1] and lo[0] <= hi[1],
            "minimum_fixed_endpoint_interval_gap": min(
                abs(roots[scalars[1], end][field]-roots[scalars[0], end][field])-2*rounding for end in ends)}


fields = ("root_kappa", "root_yukawa")
endpoint_changes = {f"{m:g}": {f: changes(roots[m, ends[-1]], roots[m, ends[0]], f) for f in fields}
                    for m in scalars}
scalar_changes = {f"{e:g}": {f: changes(roots[scalars[1], e], roots[scalars[0], e], f) for f in fields}
                  for e in ends}
print(json.dumps({"half_rounding_unit": rounding, "full_to_reduced_endpoint": endpoint_changes,
                  "scalar_1e9_to_1e3": scalar_changes, "bands": {f: bands(f) for f in fields}}, indent=2))
