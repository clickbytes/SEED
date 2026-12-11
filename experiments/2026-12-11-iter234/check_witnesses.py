"""Recompute 224 feasibility and maxima without its optimizer or saved audit."""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
audit = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
profile = json.loads((ROOT / "2026-12-11-iter224" / "results.json").read_text())
protocol = profile["protocol"]
target, tol = map(np.array, (protocol["targets"], protocol["tolerances"]))
rows = []
for trial in profile["trials"]:
    point = np.asarray(trial["physical_inputs"])
    # Stored flavor labels and quark sign choices define the independent reconstruction.
    left = audit["INV"]["up_rotation"](trial["signs"])
    is_120 = int(trial["alignment"] == "120")
    op = protocol["operator"]
    obs = audit["observe"](point[None, :], left, is_120, op, 0)
    forward = audit["forward_gate_and_determinant"](point, left, is_120, op, trial["signs"], 0)
    solar, atm, reactor = forward["mixing_angles"]
    numbers = np.array([obs["delta_from_j_and_moduli_deg"], atm, reactor, solar])
    mass, gate = obs["mee_meV"], forward["independent_gate"]
    scaled = (numbers - target) / tol
    expected = [trial["delta_deg"], trial["angles_sin2"][1],
                trial["angles_sin2"][2], trial["angles_sin2"][0]]
    np.testing.assert_allclose(numbers, expected, rtol=0, atol=1e-8)
    np.testing.assert_allclose([mass, gate], [trial["m_bb_meV"], trial["gate"]], rtol=0, atol=1e-8)
    assert gate <= 1 and np.max(np.abs(scaled)) <= 1
    assert 0.029 <= point[5] <= 0.0308 and point[2] <= 2
    rows.append({"alignment": trial["alignment"], "anchor": trial["anchor_id"],
                 "seed": trial["seed"], "mass_meV": mass, "gate": gate,
                 "target_residuals_scaled": scaled.tolist(), "ratio": float(point[5]),
                 "heavy_ratio": float(point[2]), "scaled_margin": float(1-np.max(np.abs(scaled)))})
assert len(rows) == 14
tops = {key: max((r for r in rows if r["alignment"] == key), key=lambda r: r["mass_meV"])
        for key in ("102", "120")}
print(json.dumps({"best": tops, "saved_witnesses": rows,
                  "120_shortfall_to_lower_target_meV": 2.999-tops["120"]["mass_meV"]}, indent=2))
