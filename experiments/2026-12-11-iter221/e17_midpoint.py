"""Local continuation of two saved physical solutions to one E17 curve point."""
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "2026-12-11-iter219"
TOOLS = runpy.run_path(str(PRIOR / "joint_atmospheric_target.py"))
TOL = np.array([0.1, 0.001, 0.0001, 0.00001])


def solar_on_curve(reactor):
    atmospheric, delta = 0.447, np.deg2rad(105.0)
    def equation(solar):
        a = np.sqrt(solar * atmospheric)
        b = np.sqrt((1 - solar) * (1 - atmospheric) * reactor)
        return a*a + b*b - 2*a*b*np.cos(delta) - 1/6
    lo, hi = 0.25, 0.4
    assert equation(lo) < 0 < equation(hi)
    for _ in range(60):
        mid = (lo + hi) / 2
        if equation(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def solve(entry, target, solar, fixed=()):
    lookup = TOOLS["CHECK"]
    group = dict(entry, root=entry["root"], operator=entry["operator"])
    left = lookup["INVERSE"]["up_rotation"](group["signs"])
    alignment = int(group["alignment"] == "120")
    def evaluate(points):
        _, gate, model, lepton, valid = lookup["evaluate"](points, left, group, group["root"], 0)
        scored = lookup["INVERSE"]["SHARED"]["evaluate"](model, alignment, left, group["operator"])
        obs = np.column_stack((lepton[:, 0], lepton[:, 1], scored[:, 11], scored[:, 12]))
        return (obs-target)/TOL, gate, valid, model

    point = np.array(entry["best"]["unit_coordinates"])
    accepted_steps = 0
    for _ in range(100):
        residual = evaluate(point[None, :])[0][0]
        if np.max(np.abs(residual)) < 0.0005:
            break
        h = np.where(point > 0.5, -1e-5, 1e-5)
        differences = evaluate(point + np.diag(h))[0] - residual
        jacobian = (differences / h[:, None]).T
        free = [axis for axis in range(len(point)) if axis not in fixed]
        step = np.zeros_like(point)
        step[free] = np.linalg.lstsq(jacobian[:, free], -residual, rcond=1e-9)[0]
        step *= min(1.0, 0.08/max(1e-15, np.max(np.abs(step))))
        trials = np.clip(point + step * 0.5**np.arange(8)[:, None], 0, 1)
        residuals, gate, valid, _ = evaluate(trials)
        losses = np.sum(residuals**2, axis=1)
        losses[~valid | (gate > 1)] = np.inf
        best = int(np.argmin(losses))
        if losses[best] >= residual @ residual:
            break
        point = trials[best]
        accepted_steps += 1
    residuals, gate, valid, model = evaluate(point[None, :])
    audit = TOOLS["AUDIT"]["forward_gate_and_determinant"](
        model[0], left, alignment, group["operator"], group["signs"])
    obs = TOOLS["AUDIT"]["observe"](model, left, alignment, group["operator"])
    solar_out, atm_out, reactor_out = audit["mixing_angles"]
    checked = np.array([obs["delta_from_j_and_moduli_deg"], obs["mee_meV"], atm_out, reactor_out])
    np.testing.assert_allclose(checked, target + residuals[0]*TOL, atol=1e-9, rtol=0)
    np.testing.assert_allclose(gate[0], audit["independent_gate"], atol=1e-9, rtol=0)
    return {"alignment": group["alignment"], "steps": accepted_steps,
            "gate": float(audit["independent_gate"]), "unit": point.tolist(),
            "physical": model[0].tolist(), "observables": checked.tolist(),
            "solar": float(solar_out), "max_scaled_residual": float(np.max(np.abs((checked-target)/TOL))),
            "passes": bool(valid[0] and audit["independent_gate"] <= 1 and
                           np.all(np.abs(checked-target) <= TOL) and abs(solar_out-solar) <= 1e-4)}


def main():
    rows = json.loads((PRIOR / "results.json").read_text())["alignments"]
    target = np.array([105., 3., 0.447, np.mean([r["independent_forward"]["mixing_angles"][2]
                                                for r in rows])])
    solar = solar_on_curve(target[-1])
    result = {"order": ["delta_deg", "mee_meV", "sin2_theta23", "sin2_theta13"],
              "target": target.tolist(), "derived_solar": solar,
              "tolerance": TOL.tolist(), "derived_solar_tolerance": 0.0001,
              "witnesses": [solve(row, target, solar) for row in rows]}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
