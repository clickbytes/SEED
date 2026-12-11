"""Reproduce the finite-grid sensitivity checks from the recorded L11 output."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
source = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "l11-source.txt"
data = source.read_bytes()
lines = data.decode("utf-8-sig").splitlines()
roots, grids = {}, defaultdict(list)
number = r"[-+\d.eE]+"
for line in lines:
    root = re.fullmatch(r"\s*(M_Pl|M_Pl/sqrt\(2\)|reduced M_Pl)\s+(" + number + r")\s+(" + number + r")\s+(" + number + r")\s+(" + number + r")\s+(" + number + r")", line)
    if root:
        _, end, scalar, kappa, yukawa, mass = root.groups()
        roots[float(scalar), float(end)] = (float(kappa), float(yukawa), float(mass))
        continue
    header = re.search(r"M_S = (" + number + r") GeV, end scale .+ = (" + number + r") GeV", line)
    if header:
        key = tuple(map(float, header.groups()))
    row = re.fullmatch(r"\s*(" + number + r")\s+(" + number + r")\s+(" + number + r")\s+(interior|end)\s+(" + number + r")\s+(\S+)", line)
    if row:
        yukawa, kappa, touch, position, beta, mass = row.groups()
        grids[key].append((float(yukawa), float(kappa), float(touch), position, float(beta), mass))

assert len(roots) == len(grids) == 6 and roots.keys() == grids.keys()
checked = []
for (scalar, end), rows in grids.items():
    kappa, root_y, root_mass = roots[scalar, end]
    interior = [r for r in rows if r[3] == "interior"]
    endpoint = [r for r in rows if r[3] == "end"]
    left, right = interior[-1], endpoint[0]
    assert left[0] < root_y < right[0]
    assert all(r[4] < 0 for r in endpoint)
    ymax_beta = max(abs(r[4]) for r in interior)
    min_end_beta = min(abs(r[4]) for r in endpoint)
    checked.append({"scalar_mass_GeV": scalar, "endpoint_GeV": end, "grid_points": len(rows),
                    "bracket_yukawa": [left[0], right[0]], "root_yukawa": root_y,
                    "root_mass_GeV": root_mass, "root_kappa": kappa,
                    "largest_interior_abs_beta": ymax_beta, "smallest_endpoint_abs_beta": min_end_beta,
                    "endpoint_min_to_interior_max_beta_ratio": min_end_beta/ymax_beta})

scalars = sorted({key[0] for key in roots})
ends = sorted({key[1] for key in roots})
mass_at = lambda scalar, end: roots[scalar, end][2]
scale_ratios = {f"{scalar:g}": mass_at(scalar, ends[-1])/mass_at(scalar, ends[0]) for scalar in scalars}
scalar_drift = {f"{end:g}": (mass_at(scalars[0], end)/mass_at(scalars[-1], end)-1)*100 for end in ends}
touch_drifts = {}
for scalar in scalars:
    interiors = [{r[0]: r[2] for r in grids[scalar, end] if r[3] == "interior"} for end in ends]
    common = set.intersection(*(set(group) for group in interiors))
    spread = {str(y): (max(group[y] for group in interiors)/min(group[y] for group in interiors)-1)*100
              for y in sorted(common)}
    touch_drifts[f"{scalar:g}"] = spread
print(json.dumps({"source_sha256": sha256(data).hexdigest(), "brackets": checked,
                  "endpoint_heavy_mass_ratios": scale_ratios, "scalar_mass_change_percent": scalar_drift,
                  "common_interior_touch_scale_spread_percent": touch_drifts}, indent=2))
