"""Re-solve L11 endpoints rather than merely convert the output mass."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter259" / "output-rg.txt").read_text())
controls = sorted((r for r in saved["intermediate"] if r["scalar_GeV"] == scalar),
                  key=lambda r:r["endpoint_GeV"])[::2]
assert len(controls) == 3
source_inputs = event["old_inputs"]


def fixed_light(ev):
    def inputs(*args):
        return replace(source_inputs(*args), steps=800, m_nu=ev*1e-9)
    return inputs


groups = []
for archived in controls:
    endpoint = archived["endpoint_GeV"]
    module.M_PL_GEV = endpoint
    namespace["inputs"] = fixed_light(.05)
    center = event["solve"](scalar, [archived["kappa"],archived["yukawa"]])
    rows = []
    for light in (.04,.05,.06):
        namespace["inputs"] = fixed_light(light)
        root = center if light == .05 else event["solve"](scalar, center[:2])
        k, y, mass, lam, beta = map(float, root)
        calculated_mass = y*y*246.22**2/(2*light*1e-9)
        assert abs(calculated_mass/mass-1) < 1e-12
        frozen = float(center[2])*.05/light
        rows.append({"light_mass_eV": light, "root": root.tolist(), "seesaw_mass_check_GeV": calculated_mass,
                     "frozen_yukawa_mass_GeV": frozen,
                     "RG_minus_frozen_mass_pct": 100*(mass/frozen-1),
                     "RG_relative_kappa_yukawa_changes_pct": (100*(root[:2]/center[:2]-1)).tolist()})
    plus, minus = np.array(rows[-1]["root"]), np.array(rows[0]["root"])
    response = np.log(plus[:3]/minus[:3])/np.log(.06/.04)
    groups.append({"endpoint_GeV": endpoint, "rows": rows, "finite_log_response": response.tolist()})
namespace["inputs"] = source_inputs
print(json.dumps({"scalar_GeV":scalar,"root_order":["kappa","y_N","M_N","lambda","beta_lambda"],
                  "event_base_steps":800,"groups":groups},indent=2))
