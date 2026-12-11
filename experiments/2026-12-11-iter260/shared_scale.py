"""Compute the shared scale window for independently reconstructed witnesses."""
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def read(iteration, name):
    return json.loads((root / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


baseline = .002514
control = next(w for w in read(221, "output-midpoint.txt")["witnesses"]
               if w["alignment"] == "102" and w["passes"])
mass = {"102": control["observables"][1],
        "120": read(232, "output-refinement.txt")["best"]["audit"]["mee_meV"]}
target = [2.999, 3.001]
windows = {label: [baseline * (edge/value)**2 for edge in target]
           for label, value in mass.items()}
shared = [max(window[0] for window in windows.values()),
          min(window[1] for window in windows.values())]
assert shared[0] < baseline < shared[1]
for label, bounds in windows.items():
    for bound, wanted in zip(bounds, target, strict=True):
        assert abs(mass[label] * math.sqrt(bound/baseline) - wanted) < 1e-12
focused = baseline * (3/mass["120"])**2
assert shared[0] < focused < shared[1]
print(json.dumps({"shared_eV2": shared, "witness_intervals_eV2": windows,
                  "scale_centering_120_eV2": focused,
                  "mass_at_scale_centering_120_meV": {
                      label: value * math.sqrt(focused/baseline) for label, value in mass.items()}}, indent=2))
