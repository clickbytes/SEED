"""Pairwise equal-relative box resolution thresholds for the recorded L11 roots."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
prior = ROOT / "2026-12-11-iter240"
source = json.loads((prior / "output-l11.txt").read_text())
assert sha256((prior / "l11-source.txt").read_bytes()).hexdigest() == source["source_sha256"]
roots = {(r["scalar_mass_GeV"], r["endpoint_GeV"]): r for r in source["brackets"]}
assert len(roots) == 6
rounding = .00005
fields = {"kappa": "root_kappa", "yukawa": "root_yukawa"}


def contact(a, b):
    a, b = sorted((a, b))
    # Lower contact comes from the nearest admissible rounded values; upper
    # contact comes from the furthest, including if rounding permits equality.
    return {"nominal": (b-a)/(a+b),
            "lower": max(0., b-a-2*rounding)/(a+b),
            "upper": (b-a+2*rounding)/(a+b)}


def pair(left, right):
    values = {label: contact(roots[left][field], roots[right][field]) for label, field in fields.items()}
    # Joint boxes intersect exactly when both one-dimensional intervals do.
    values["joint"] = {bound: max(values[label][bound] for label in fields) for bound in ("nominal", "lower", "upper")}
    return {"left": left, "right": right, "resolution": values}


all_pairs = [pair(a, b) for a, b in combinations(sorted(roots), 2)]
groups = {
    "endpoint_fixed_scalar": [p for p in all_pairs if p["left"][0] == p["right"][0]],
    "scalar_fixed_endpoint": [p for p in all_pairs if p["left"][1] == p["right"][1]],
    "endpoint_pooled_scalar": [p for p in all_pairs if p["left"][1] != p["right"][1]],
    "scalar_pooled_endpoint": [p for p in all_pairs if p["left"][0] != p["right"][0]],
}
out = {}
for group, pairs in groups.items():
    stats = {}
    for label in ("kappa", "yukawa", "joint"):
        limits = {bound: min(p["resolution"][label][bound] for p in pairs) for bound in ("nominal", "lower", "upper")}
        witness = min(pairs, key=lambda p: p["resolution"][label]["lower"])
        stats[label] = {"threshold_percent": {bound: 100*value for bound, value in limits.items()},
                        "lower_bound_limiting_pair": [witness["left"], witness["right"]]}
    out[group] = {"pair_count": len(pairs), "thresholds": stats}
print(json.dumps({"rounding_half_unit": rounding, "category_resolution": out, "pairwise": all_pairs}, indent=2))
