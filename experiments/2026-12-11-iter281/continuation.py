"""Use the archived second-half controls as starts on one fixed ratio slice."""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
solver = runpy.run_path(str(ROOT / "2026-12-11-iter221/e17_midpoint.py"))
check = solver["TOOLS"]["CHECK"]
r = .029579080085459987
solar = .31532485169015323
target = np.array([255.76433268967656, 3.0, .447, .02270457184752106])
old = json.loads((ROOT / "2026-12-11-iter206" / "output-conditioned.txt").read_text())
rows = []
for group in old:
    starts = sorted((entry for entry in group["runs"] if entry["half"] == 1 and
                     entry["valid"] and entry["gate"] <= 1), key=lambda x: x["gate"])[:3]
    for seed in starts:
        physical = np.array(seed["conditioned_inputs"])
        physical[5] = r
        unit = (physical-check["LOW"])/(check["HIGH"]-check["LOW"])
        source = {**group, "root": seed["root"], "best": {"unit_coordinates": unit.tolist()}}
        fit = solver["solve"](source, target, solar, fixed=(5,))
        rows.append({"operator": group["operator"], "signs": group["signs"], "seed": seed["seed"],
                     "root": seed["root"], "anchor_gate_before_ratio_change": seed["gate"], **fit})
print(json.dumps({"target": target.tolist(), "solar": solar, "ratio": r, "runs": rows}, indent=2))
