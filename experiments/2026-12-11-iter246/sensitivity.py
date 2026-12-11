"""Use Takagi-observable Jacobians and fixed-angle compensated perturbations."""
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
audit, check = base["AUDIT"], base["CHECK"]
target, scale, op = base["TARGETS"], base["TOLS"], base["OPERATOR"]
controls = json.loads((ROOT / "2026-12-11-iter242" / "output-mismatch.txt")
                      .read_text(encoding="utf-8-sig"))
free = np.array([0, 1, 2, 3, 4, 6])


def analysis(row):
    left = check["INVERSE"]["up_rotation"](row["signs"])
    group = {"alignment": "120", "signs": row["signs"], "mirror": 1, "root": 1, "operator": op}

    def observe(x):
        eta = np.deg2rad(x[7])
        _, _, model, _, valid = check["evaluate"](x[None, :7], left, group, 1, 0, np.array([eta]))
        point = model[0]
        obs = audit["observe"](model, left, 1, op, eta)
        ind = audit["forward_gate_and_determinant"](point, left, 1, op, row["signs"], eta)
        solar, atm, reactor = ind["mixing_angles"]
        m3 = np.sqrt(2.514e-3) * 1000
        a = m3*np.sqrt(point[5])*solar*(1-reactor)
        b = m3*reactor
        mass = obs["mee_meV"]
        phi = np.degrees(np.arccos((mass*mass-a*a-b*b)/(2*a*b)))
        angular = (np.array([obs["delta_from_j_and_moduli_deg"], atm, reactor, solar])-target)/scale
        return np.r_[angular, mass, phi], bool(valid[0]), ind["independent_gate"], point

    origin = np.r_[row["unit"], 0.]
    origin[5] = 1.
    y = observe(origin)[0]
    derivatives = []
    for h in (1e-4, 1e-5):
        jacobian = np.zeros((6, 8))
        for i in range(8):
            step = np.eye(8)[i] * h
            if i < 7 and origin[i]+h > 1:
                jacobian[:, i] = (3*y-4*observe(origin-step)[0]+observe(origin-2*step)[0])/(2*h)
            elif i < 7 and origin[i]-h < 0:
                jacobian[:, i] = (-3*y+4*observe(origin+step)[0]-observe(origin+2*step)[0])/(2*h)
            else:
                jacobian[:, i] = (observe(origin+step)[0]-observe(origin-step)[0])/(2*h)
        with_eta = np.r_[free, 7]
        angles = jacobian[:3, free]
        singulars = np.linalg.svd(jacobian[:4, with_eta], compute_uv=False)
        free_eta = np.linalg.lstsq(angles, -jacobian[:3, 7], rcond=1e-8)[0]
        free_ratio = np.linalg.lstsq(angles, jacobian[:3, 5], rcond=1e-8)[0]
        _, _, vh = np.linalg.svd(jacobian[:3, with_eta], full_matrices=True)
        null_directions = vh[3:]
        derivatives.append({
            "step": h, "four_angle_singular_values_on_face": singulars.tolist(),
            "three_angle_singular_values_enabling_compensation": np.linalg.svd(angles, compute_uv=False).tolist(),
            "compensated_eta_derivatives": (jacobian[:, 7]+jacobian[:, free]@free_eta).tolist(),
            "uncompensated_eta_derivatives": jacobian[:, 7].tolist(),
            "compensated_ratio_inward_derivatives_per_unit": (-jacobian[:, 5]+jacobian[:, free]@free_ratio).tolist(),
            "mass_and_phase_projection_norms_on_face": np.linalg.norm(
                jacobian[4:, with_eta]@null_directions.T, axis=1).tolist(),
            "jacobian": jacobian.tolist()})

    continuation = []
    for eta in (-.05, -.01, .01, .05):
        def candidate(v):
            x = origin.copy()
            x[free], x[7] = v, eta
            return observe(x)

        solution = least_squares(lambda v: candidate(v)[0][:3], origin[free],
                                 bounds=(0, 1), gtol=1e-12, xtol=1e-14,
                                 ftol=1e-14, max_nfev=150)
        obs, roots_valid, gate, point = candidate(solution.x)
        verified = bool(roots_valid and gate <= 1 and point[2] <= 2 and
                        .029 <= point[5] <= .0308 and np.max(np.abs(obs[:4])) <= 1e-7)
        continuation.append({"eta_deg": eta, "gate": gate, "heavy": float(point[2]),
                             "ratio": float(point[5]), "max_scaled_angle_res": float(np.max(np.abs(obs[:4]))),
                             "mass_change_meV": float(obs[4]-y[4]), "relative_phase_change_deg": float(obs[5]-y[5]),
                             "verified": verified})
    return {"signs": row["signs"], "baseline": y.tolist(),
            "derivative_order": ["delta_scaled", "atmospheric_scaled", "reactor_scaled", "solar_scaled",
                                 "m_bb_meV", "relative_phase_deg"],
            "derivatives": derivatives, "finite_control": continuation}


rows = [analysis(row) for row in controls["trials"] if not row["direction"] and row["verified_angles_and_gate"]]
print(json.dumps({"results": rows}, indent=2))
