"""Reproduce the conditional normalization sensitivity of the 232 point."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
result = json.loads((ROOT / "2026-12-11-iter232" / "output-refinement.txt")
                    .read_text(encoding="utf-8-sig"))["best"]
mass = result["audit"]["mee_meV"]
assert 2.999 < mass < 3.001
ratio = result["physical"][5]
solar, _, reactor = result["audit"]["mixing_angles"]
m3 = math.sqrt(2.514e-3) * 1000
factor = 3.000 / mass
assert abs(mass * factor - 3.0) < 1e-14
assert abs((m3 * factor * math.sqrt(ratio) / (m3 * factor))**2 - ratio) < 1e-14
before = {"m3_squared_eV2": (m3/1000)**2, "sum_meV": m3*(1+math.sqrt(ratio)),
          "beta_meV": m3*math.sqrt(ratio*solar*(1-reactor) + reactor)}
after = {k: v*factor**(2 if k == "m3_squared_eV2" else 1) for k, v in before.items()}
print(json.dumps({"mass_before_meV": mass, "mass_after_meV": mass*factor,
                  "scale_factor": factor, "original": before, "rescaled": after}, indent=2))
