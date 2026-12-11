"""Invert the two-term effective mass once the oscillation inputs are fixed."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M3 = math.sqrt(2.514e-3) * 1000


def read(round_number, name):
    return json.loads((ROOT / f"2026-12-11-iter{round_number}" / name)
                      .read_text(encoding="utf-8-sig"))


def amplitudes(ratio, solar, reactor):
    return M3 * math.sqrt(ratio) * solar * (1-reactor), M3 * reactor


def phase(mass, a, b):
    cosine = (mass**2-a*a-b*b)/(2*a*b)
    assert -1 <= cosine <= 1
    return math.degrees(math.acos(cosine))


midpoint = read(221, "output-midpoint.txt")
solar, reactor = midpoint["derived_solar"], midpoint["target"][3]
amps_low, amps_high = (amplitudes(r, solar, reactor) for r in (0.029, 0.0308))
lower_mass, upper_mass = 2.999, 3.001
# When mass > b, d(cos phase)/da < 0 and d(cos phase)/dmass > 0.
assert lower_mass > amps_low[1]
outer = [phase(upper_mass, *amps_low), phase(lower_mass, *amps_high)]
assert outer[0] < outer[1]
rows = []
for iteration, name in [(221, "output-midpoint.txt"), (222, "output-boundary.txt"),
                         (223, "output-handoff.txt")]:
    bench = read(iteration, name)
    witnesses = bench.get("witnesses")
    if witnesses is None:
        witnesses = [row["midpoint"] for row in bench["hits"]]
    for row in witnesses:
        _, mass, _, s13 = row["observables"]
        rows.append({"iteration": iteration, "alignment": row["alignment"], "target_passed": row["passes"],
                     "phase_deg_folded": phase(mass, *amplitudes(row["physical"][5], row["solar"], s13))})
print(json.dumps({"term_amplitudes_meV_at_ratio_bounds": [amps_low, amps_high],
                  "target_phase_deg_folded": outer, "saved_witnesses": rows}, indent=2))
