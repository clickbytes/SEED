"""Reproduce the exact-angle pair using one shared atmospheric scale."""
import json
import math
import runpy
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def read(iteration, name):
    return json.loads((root / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


solver = runpy.run_path(str(root / "2026-12-11-iter221/e17_midpoint.py"))
np = solver["np"]
original = read(219, "results.json")["alignments"]
fixed = read(221, "output-midpoint.txt")
data = read(257, "output-scale.txt")
control = data["saved_point_rescalings"][1]
s0 = .002514
scale = s0 + control["scale_shift_for_central_target_eV2"]
factor = math.sqrt(scale/s0)
target = np.array(fixed["target"])
target[1] /= factor
entry = next(w for w in original if w["alignment"] == "102")
entry["best"]["unit_coordinates"] = next(w["unit"] for w in fixed["witnesses"] if w["alignment"] == "102")
fit = solver["solve"](entry, target, fixed["derived_solar"])
assert fit["passes"]
ratio_102 = fit["physical"][5]
print(json.dumps({"common_scale_eV2": scale,
                  "aligned_102": {"fit": fit, "scaled_mass_meV": fit["observables"][1]*factor,
                                  "solar_eV2": scale*ratio_102},
                  "aligned_120": {"control": control["label"], "gate": control["gate"],
                                  "scaled_mass_meV": control["original_normalization_mass_meV"]*factor,
                                  "ratio": .0308, "solar_eV2": scale*.0308}}, indent=2))
