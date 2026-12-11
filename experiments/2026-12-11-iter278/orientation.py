"""Check the exact orientation identity with independently reconstructed witnesses."""
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
audit = runpy.run_path(str(ROOT / "2026-12-11-iter204/independent_audit.py"))


def load(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


start = load(219, "results.json")["alignments"]
control = load(221, "output-midpoint.txt")["witnesses"]
rows = []
saved = load(232, "output-refinement.txt")["best"]
anchor = next(row for row in load(224, "results.json")["anchors"] if row["id"] == saved["start"])
comparisons = list(zip(start, control, strict=True))
comparisons.append(({**anchor, "operator": (3, 4.5, 1/6)},
                    {"alignment": "120", "physical": saved["physical"]}))
for seed, point in comparisons:
    left = audit["INV"]["up_rotation"](seed["signs"])
    info = audit["observe"](np.array([point["physical"]]), left,
                            int(point["alignment"] == "120"), seed["operator"])
    raw = info["delta_raw_deg"]
    jq = info["jq_quartet_12"]
    sign = np.sign(jq)
    orient = (raw*sign) % 360
    conjugated = ((-raw)*(-sign)) % 360
    lepton_only = ((-raw)*sign) % 360
    assert abs(orient-info["delta_from_j_and_moduli_deg"]) < 1e-10
    assert abs(orient-conjugated) < 1e-10
    rows.append({"alignment": point["alignment"], "raw_deg": raw, "Jq": jq,
                 "oriented_deg": orient, "after_full_conjugation_deg": conjugated,
                 "after_lepton_only_conjugation_deg": lepton_only})
print(json.dumps(rows, indent=2))
