"""Quantify the target shortfall as phase or scale shifts."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


target = read(221, "output-midpoint.txt")
phi = read(230, "output-ratio.txt")["fixed_folded_phase_deg"]
m3 = math.sqrt(2.514e-3) * 1000
solar, reactor = target["derived_solar"], target["target"][3]
a, b = m3*math.sqrt(.0308)*solar*(1-reactor), m3*reactor
mass = math.sqrt(a*a+b*b+2*a*b*math.cos(math.radians(phi)))
rows = []
for wanted in (2.999, 3.000, 3.001):
    phase = math.degrees(math.acos((wanted*wanted-a*a-b*b)/(2*a*b)))
    scale = wanted/mass
    reconstructed = math.sqrt(a*a+b*b+2*a*b*math.cos(math.radians(phase)))
    assert abs(reconstructed-wanted) < 1e-12
    rows.append({"mass_meV": wanted, "phase_deg_at_original_scale": phase,
                 "phase_change_deg": phase-phi, "m3_scale_factor_at_original_phase": scale,
                 "delta_m3_squared_eV2": (scale*scale-1)*2.514e-3})
print(json.dumps({"mass_at_midpoint_angles_and_saved_phase_meV": mass, "alternatives": rows}, indent=2))
