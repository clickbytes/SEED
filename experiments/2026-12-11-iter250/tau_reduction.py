"""Use the exact tau row to reduce fixed-angle alignment-120 kinematics."""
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


def algebra(r):
    delta, s23, s13, s12 = target
    tau3 = (1-s23)*(1-s13)
    m3_sq = 2/(r*(5/6)+(1-r)*tau3)
    eps = m3_sq*np.sqrt(r)/6
    cos_alpha = ((1+r)*m3_sq-4-25*eps*eps)/(8*eps)
    assert abs(cos_alpha) <= 1
    a, b = np.array([0, 1, -1]), np.array([1, 2, 0])
    m3_mev = np.sqrt(2.514e-3)*1000
    A, B = m3_mev*np.sqrt(r)*s12*(1-s13), m3_mev*s13
    rows = []
    for alpha_sign in (1, -1):
        alpha = alpha_sign*np.arccos(cos_alpha)
        m = np.outer(a, a)+eps*np.exp(1j*alpha)*np.outer(b, b)
        takagi, spectrum, _ = audit["takagi_by_hermitian_eigensystem"](m)
        np.testing.assert_allclose(spectrum[1:]**2, m3_sq*np.array([r, 1]), atol=1e-12)
        np.testing.assert_allclose(abs(takagi[2, 2])**2, tau3, atol=1e-12)
        for dirac_sign in (1, -1):
            cp = np.exp(1j*np.deg2rad(delta*dirac_sign))
            ve2_over_ve3 = np.sqrt(s12*(1-s13)/s13)*cp
            vt2_over_vt3 = (-np.sqrt((1-s12)*s23)-np.sqrt(s12*(1-s23)*s13)*cp)/np.sqrt(tau3)
            e_ratio = ve2_over_ve3*(takagi[2, 1]/takagi[2, 2])/vt2_over_vt3
            relative = np.angle(e_ratio**2)
            mass = abs(A*np.exp(1j*relative)+B)
            rows.append({"alpha_deg_signed": float(np.degrees(alpha)), "raw_delta_deg_signed": delta*dirac_sign,
                         "folded_relative_deg": float(abs(np.degrees(relative))), "mass_meV": float(mass)})
    return {"rnu": r, "tau3_modsq": tau3, "lambda3_dimensionless": m3_sq, "eps": eps,
            "cos_alpha": cos_alpha, "candidates": rows}


def trace(row):
    group = {"alignment": "120", "signs": row["signs"], "mirror": 1, "root": 1, "operator": op}
    left = check["INVERSE"]["up_rotation"](row["signs"])
    origin = np.array(row["unit"])
    origin[5] = 1.
    free = np.arange(5)

    def observe(unit, eta_deg):
        eta = np.deg2rad(eta_deg)
        _, _, model, _, valid = check["evaluate"](unit[None, :], left, group, 1, 0, np.array([eta]))
        blocks = check["INVERSE"]["SHARED"]["blocks"]
        L = blocks(model, op, np.array([eta]))[2][0]
        L0 = blocks(model, op, np.array([0.]))[2][0]
        H, H0 = L@L.conj().T, L0@L0.conj().T
        D = np.diag([np.exp(1j*eta), 1])
        np.testing.assert_allclose(H, D@H0@D.conj().T, atol=1e-13)
        np.testing.assert_allclose(np.linalg.eigvalsh(H), np.linalg.eigvalsh(H0), atol=1e-13)
        gap = np.linalg.eigvalsh(H)[1]-np.linalg.eigvalsh(H)[0]
        rotation = np.array([(H[0, 0]-H[1, 1]).real/gap, np.angle(H[0, 1])])
        return model, bool(valid[0]), rotation

    baseline_model, _, rotation = observe(origin, 0)
    baseline = audit["observe"](baseline_model, left, 1, op, 0.)
    rows = []
    for sign in (-1, 1):
        current = origin.copy()
        for abs_eta in (.1, .25, .5, 1., 2.):
            eta_deg = sign*abs_eta

            def at(v):
                unit = origin.copy()
                unit[free] = v
                return observe(unit, eta_deg)

            def residual(v):
                diff = at(v)[2]-rotation
                return np.array([diff[0], np.angle(np.exp(1j*diff[1]))])

            fit = least_squares(residual, current[free], bounds=(0, 1), gtol=1e-13,
                                xtol=1e-14, ftol=1e-14, max_nfev=150)
            model, valid, effective_rot = at(fit.x)
            eta = np.deg2rad(eta_deg)
            obs = audit["observe"](model, left, 1, op, eta)
            ind = audit["forward_gate_and_determinant"](model[0], left, 1, op, row["signs"], eta)
            solar, atm, reactor = ind["mixing_angles"]
            maxres = float(max(abs((np.array([obs["delta_from_j_and_moduli_deg"], atm, reactor, solar])-target)/scale)))
            gate, heavy = ind["independent_gate"], model[0, 2]
            verified = bool(valid and gate <= 1 and heavy <= 2 and maxres <= 1e-7)
            if verified:
                current[free] = fit.x
            rows.append({"eta_deg": eta_deg, "gate": gate, "heavy": float(heavy),
                         "max_scaled_angle_res": maxres,
                         "charged_rotation_res": float(np.max(np.abs(residual(fit.x)))),
                         "mass_change_meV": obs["mee_meV"]-baseline["mee_meV"],
                         "verified": verified})
    return {"signs": row["signs"], "neutrino_alpha_deg": float(np.degrees(baseline_model[0, 6])),
            "raw_delta_deg": baseline["delta_raw_deg"], "mass_meV": baseline["mee_meV"], "path": rows}


print(json.dumps({"algebra": algebra(.0308),
                  "continuation": [trace(row) for row in controls["trials"]
                                   if not row["direction"] and row["verified_angles_and_gate"]]},
                 indent=2))
