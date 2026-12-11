"""Reproduce the verified subset of the reflected-phase protocol."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def in_circular_interval(low, high, value):
    return any(low <= value+offset <= high for offset in (-360, 0, 360))


def tau(delta, solar, atmospheric, reactor):
    a = math.sqrt(solar*atmospheric)
    b = math.sqrt((1-solar)*(1-atmospheric)*reactor)
    return a*a+b*b-2*a*b*math.cos(math.radians(delta))


midpoint = read(ROOT / "2026-12-11-iter221" / "output-midpoint.txt")
provenance = read(ROOT / "2026-12-11-iter258" / "nufit61_provenance.json")
delta, mass, atmosphere, reactor = midpoint["target"]
solar = midpoint["derived_solar"]
reflection = (360-delta) % 360
kinematics = [tau(angle, solar, atmosphere, reactor) for angle in (delta, reflection)]
assert max(abs(value-1/6) for value in kinematics) < 1e-12
tolerance = midpoint["tolerance"][0]
comparisons = []
for dataset, record in provenance["normal_ordering_table"].items():
    low, high = record["intervals_3sigma"]["DCP"]
    comparisons.append({"variant": dataset, "rounded_phase_3sigma": [low, high],
                        "original_endpoints_in_phase_interval": [in_circular_interval(low, high, delta+d)
                                                                 for d in (-tolerance, tolerance)],
                        "reflected_endpoints_in_phase_interval": [in_circular_interval(low, high, reflection+d)
                                                                  for d in (-tolerance, tolerance)]})
result = {"original_delta_deg": delta, "reflected_delta_deg": reflection,
          "shared_target_mass_meV": mass, "shared_solar_sin2": solar,
          "tau_probability_original_and_reflected": kinematics,
          "published_scalar_controls": comparisons,
          "raw_triple_scores": None, "reflected_full_fit_run": False}
(HERE / "output-reflected.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
