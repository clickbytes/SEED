"""Conservative interval allowing the full solar/reactor target box."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


def folded(mass, a, b):
    return math.degrees(math.acos((mass**2-a*a-b*b)/(2*a*b)))


data = read(221, "output-midpoint.txt")
solar, reactor = data["derived_solar"], data["target"][3]
ds, dr = data["derived_solar_tolerance"], data["tolerance"][3]
m3 = math.sqrt(2.514e-3) * 1000
a_min = m3*math.sqrt(.029)*(solar-ds)*(1-reactor-dr)
a_max = m3*math.sqrt(.0308)*(solar+ds)*(1-reactor+dr)
b_min, b_max = m3*(reactor-dr), m3*(reactor+dr)
# Both amplitude partial derivatives of cos phase are negative when mass
# exceeds each amplitude. Independent endpoints enlarge the angle box.
assert max(a_max, b_max) < 2.999
lo, hi = folded(3.001, a_min, b_min), folded(2.999, a_max, b_max)
rows = []
for iteration, name in [(221, "output-midpoint.txt"), (222, "output-boundary.txt"),
                         (223, "output-handoff.txt")]:
    result = read(iteration, name)
    for row in result.get("witnesses", [h["midpoint"] for h in result.get("hits", [])]):
        _, mass, _, s13 = row["observables"]
        phi = folded(mass, m3*math.sqrt(row["physical"][5])*row["solar"]*(1-s13), m3*s13)
        rows.append({"iteration": iteration, "alignment": row["alignment"], "folded_deg": phi,
                     "passes_phase_interval": lo <= phi <= hi,
                     "passes_angle_box": abs(s13-reactor) <= dr and abs(row["solar"]-solar) <= ds})
print(json.dumps({"phase_deg_enclosure": [lo, hi], "witnesses": rows}, indent=2))
