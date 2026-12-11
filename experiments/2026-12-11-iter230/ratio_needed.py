"""Algebraic ratio needed at fixed PMNS angles and fixed relative phase."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M3 = math.sqrt(2.514e-3) * 1000


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


point = next(row for row in read(222, "output-boundary.txt")["witnesses"] if row["alignment"] == "120")
target = read(221, "output-midpoint.txt")
_, mass, _, s13 = point["observables"]
s12 = point["solar"]
a = M3 * math.sqrt(point["physical"][5]) * s12 * (1-s13)
b = M3 * s13
cosine = (mass*mass-a*a-b*b)/(2*a*b)
rows = {}
for label, solar, reactor in [("saved", s12, s13), ("target", target["derived_solar"], target["target"][3])]:
    b = M3*reactor
    results = []
    for wanted in [2.999, 3.000, 3.001]:
        a = -b*cosine + math.sqrt(wanted*wanted-b*b*(1-cosine*cosine))
        r = (a/(M3*solar*(1-reactor)))**2
        reconstructed = math.sqrt(a*a+b*b+2*a*b*cosine)
        assert abs(reconstructed-wanted) < 1e-12
        results.append({"mass_meV": wanted, "ratio_needed": r, "excess_over_cap": r-0.0308})
    rows[label] = results
print(json.dumps({"fixed_folded_phase_deg": math.degrees(math.acos(cosine)), "ratios": rows}, indent=2))
