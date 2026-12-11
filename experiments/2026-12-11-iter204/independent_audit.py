"""Independent CP-convention audit of the iter196/198/200/201 witnesses.

This deliberately does not import or call iter200.lepton_holdout.  It rebuilds
the charged-current matrices and computes quark J from two quartets.  Lepton
delta is recovered once from J and once from |U_mu1| using PDG moduli.
"""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
INV = runpy.run_path(str(ROOT / "2026-12-11-iter198" / "inverse_factor.py"))
SHARED = INV["SHARED"]


def sorted_left(matrix):
    # SVD orders singular values high-to-low; retain that order here.
    return np.linalg.svd(matrix, full_matrices=True)[0]


def takagi_by_hermitian_eigensystem(matrix):
    # For symmetric M, eigenvectors of M M^dagger are the conjugates of
    # Takagi columns. Conjugate and fix phases using U^T M U = positive diag.
    values, vectors = np.linalg.eigh(matrix @ matrix.conj().T)
    vectors = vectors[:, np.argsort(values)]
    takagi = vectors.conj()
    phases = np.diag(takagi.T @ matrix @ takagi)
    takagi *= np.exp(-0.5j * np.angle(phases))[None, :]
    diag = takagi.T @ matrix @ takagi
    return takagi, np.sqrt(np.maximum(values[np.argsort(values)], 0)), diag


def observe(points, left, alignment, operator, eta=0.0):
    # `points` are the physical coordinates y,z,r,beta,phi,r_nu,alpha.
    _, down, charged, _ = SHARED["blocks"](points, operator, np.array([eta]))
    ud = sorted_left(down[0])[:, ::-1]
    ue = sorted_left(charged[0])[:, ::-1]
    d3 = np.eye(3, dtype=complex)
    d3[:2, :2] = ud
    ckm = left.conj().T @ d3
    j1 = np.imag(ckm[0, 0] * ckm[1, 1] * ckm[0, 1].conj() * ckm[1, 0].conj())
    j2 = np.imag(ckm[0, 1] * ckm[1, 2] * ckm[0, 2].conj() * ckm[1, 1].conj())

    rnu, alpha = points[0, 5:]
    h = 6 * (1 + rnu) / np.sqrt(rnu) - 8 * np.cos(alpha)
    eps = 8 / (h + np.sqrt(h * h - 400))
    a = np.array([0, 1, -1])
    b = np.array(((1, 0, 2), (1, 2, 0))[alignment])
    m = np.outer(a, a) + eps * np.exp(1j * alpha) * np.outer(b, b)
    un, masses_dimless, diagonal = takagi_by_hermitian_eigensystem(m)
    # PMNS after charged-lepton rotation. The first neutrino state is massless.
    ue3 = np.eye(3, dtype=complex)
    ue3[:2, :2] = ue
    pmns = ue3.conj().T @ un
    q = pmns[0, 0] * pmns[1, 1] * pmns[0, 1].conj() * pmns[1, 0].conj()
    jl = q.imag
    s13sq = abs(pmns[0, 2]) ** 2
    s12sq = abs(pmns[0, 1]) ** 2 / (1 - s13sq)
    s23sq = abs(pmns[1, 2]) ** 2 / (1 - s13sq)
    s12, c12 = np.sqrt(s12sq), np.sqrt(1 - s12sq)
    s23, c23 = np.sqrt(s23sq), np.sqrt(1 - s23sq)
    s13, c13 = np.sqrt(s13sq), np.sqrt(1 - s13sq)
    jden = c12 * s12 * c23 * s23 * c13**2 * s13
    orientation = 1 if j1 >= 0 else -1
    sin_delta_raw = jl / jden
    sin_delta = orientation * sin_delta_raw
    cos_delta = (abs(pmns[1, 0]) ** 2 - s12sq * c23**2 - c12**2 * s23**2 * s13**2) / (
        2 * s12 * c12 * c23 * s23 * s13
    )
    delta_from_j_and_moduli = np.degrees(np.arctan2(sin_delta, cos_delta)) % 360
    delta_from_quartet = np.degrees(np.angle(q)) % 360

    m3 = np.sqrt(2.514e-3)
    m2 = np.sqrt(rnu) * m3
    mee = abs(pmns[0, 1] ** 2 * m2 + pmns[0, 2] ** 2 * m3) * 1000
    return {
        "jq_quartet_12": float(j1), "jq_quartet_23": float(j2),
        "jpmns_quartet": float(jl), "jpmns_orientation": orientation,
        "delta_raw_deg": float(np.degrees(np.arctan2(sin_delta_raw, cos_delta)) % 360),
        "delta_from_j_and_moduli_deg": float(delta_from_j_and_moduli),
        "delta_from_quartet_deg": float(delta_from_quartet), "mee_meV": float(mee),
        "epsilon": float(eps), "takagi_offdiag_max": float(np.max(np.abs(diagonal - np.diag(np.diag(diagonal))))),
        "takagi_diag_imag_max": float(np.max(np.abs(np.diag(diagonal).imag))),
        "unitarity_max": float(np.max(np.abs(pmns @ pmns.conj().T - np.eye(3)))),
    }


def forward_gate_and_determinant(point, left, alignment, operator, signs, eta=0.0):
    y, z, r, beta, phase, rnu, alpha = point
    direction = np.array([np.cos(beta), np.sin(beta) * np.exp(1j * phase)])
    projector = np.outer(direction.conj(), direction)
    factor = np.eye(2) - (1 - 1 / np.hypot(1, r)) * projector
    down = np.array([[0, z], [y, 1]], dtype=complex)
    light_down = down @ factor
    cx, cy, cz = operator
    charged_seed = np.array([[0, cy * y], [cz * z, cx]], dtype=complex)
    charged = factor.T @ charged_seed
    charged[0, :] *= np.exp(1j * eta)

    ud = np.linalg.svd(light_down)[0][:, ::-1]
    ue = np.linalg.svd(charged)[0][:, ::-1]
    down3 = np.eye(3, dtype=complex)
    down3[:2, :2] = ud
    vckm = left.conj().T @ down3
    k = abs(vckm[0, 1])
    md = np.linalg.svd(light_down, compute_uv=False)
    me = np.linalg.svd(charged, compute_uv=False)
    rd = md[1] / md[0]
    q = rd * me[0] / me[1]

    # The independent PMNS/Takagi path also supplies the three mixing angles.
    pmns_info = observe(np.array([point]), left, alignment, operator, eta)
    # Rebuild CSD2 |U| angles from PMNS entries in observe's local convention.
    # Recreate them here to avoid using a scored/gate output.
    h = 6 * (1 + rnu) / np.sqrt(rnu) - 8 * np.cos(alpha)
    eps = 8 / (h + np.sqrt(h * h - 400))
    aa = np.array([0, 1, -1])
    bb = np.array(((1, 0, 2), (1, 2, 0))[alignment])
    nm = np.outer(aa, aa) + eps * np.exp(1j * alpha) * np.outer(bb, bb)
    nu, _, _ = takagi_by_hermitian_eigensystem(nm)
    ue3 = np.eye(3, dtype=complex)
    ue3[:2, :2] = ue
    pmns = ue3.conj().T @ nu
    s13sq = abs(pmns[0, 2])**2
    solar = abs(pmns[0, 1])**2 / (1 - s13sq)
    atm = abs(pmns[1, 2])**2 / (1 - s13sq)
    angles = np.array([solar, atm, s13sq])

    fit = INV["SHARED"]["FIT"]
    prior = fit["PRIOR"]
    centre, width = INV["SHARED"]["CKM_CENTRE"], INV["SHARED"]["CKM_WIDTH"]
    rdlo, rdhi = np.tan([0.2169, 0.2241])**2
    base_gate = max(abs(k-centre[0])/(3*width[0]),
                    abs(rd-(rdlo+rdhi)/2)/((rdhi-rdlo)/2),
                    abs(q-10.58)/0.33,
                    float(np.max(abs((angles-prior["TARGET"][:3])/(2*prior["WIDTH"][:3])))))
    if not 0.06 <= eps <= 0.20:
        base_gate = 1000.0
    ud, _, ub = vckm[0, :]
    cd, _, cb = vckm[1, :]
    td, ts, tb = vckm[2, :]
    gamma = abs(np.degrees(np.angle(-ud*ub.conjugate()/(cd*cb.conjugate()))))
    alpha_q = abs(np.degrees(np.angle(-td*tb.conjugate()/(ud*ub.conjugate()))))
    held = np.array([alpha_q, gamma, abs(td/ts)])
    target = np.array([84.1, 68.0, 0.207])
    err_low = np.array([3.0, 4.0, np.hypot(0.001, 0.003)])
    err_high = np.array([3.7, 4.0, np.hypot(0.001, 0.003)])
    offset = held-target
    held_residuals = abs(offset)/(2*np.where(offset < 0, err_low, err_high))
    gate = max(base_gate, float(held_residuals.max()))

    # Real-mass branch convention from iter197: choose the real heavy mass
    # sign opposite to sign(det(up)), and flip the complete heavy row (B/M fixed).
    up_model = INV["SHARED"]["UP_MODEL"]
    texture, _ = up_model["decode"](INV["SHARED"]["CKM_CENTRE"][None, :],
                                      up_model["YUKAWA"][None, :],
                                      signs, return_texture=True)
    raw_det = np.linalg.det(down) * 1e4 * np.linalg.det(texture[0])
    heavy_sign = -int(np.sign(np.linalg.det(texture[0]).real))
    full_down = np.zeros((3, 3), dtype=complex)
    full_down[:2, :2] = down
    full_down[2, :2] = heavy_sign * 1e4 * r * direction
    full_down[2, 2] = heavy_sign * 1e4
    total_det = np.linalg.det(full_down) * np.linalg.det(texture[0])
    return {"independent_gate": float(gate), "shared_gate": float(base_gate),
            "held_out_quark_residuals": held_residuals.tolist(), "held_out_quark": held.tolist(),
            "ckm_modulus_us": float(k), "down_mass_ratio": float(rd),
            "charged_ratio": float(q), "mixing_angles": angles.tolist(),
            "epsilon": float(eps), "heavy_mass_sign_by_branch": heavy_sign,
            "det_full_down_vs_triangular": float(abs(np.linalg.det(full_down)-np.linalg.det(down)*heavy_sign*1e4)),
            "det_total_argument_raw_before_branch_sign_deg": float(np.degrees(np.angle(raw_det))),
            "det_total_argument_after_branch_sign_deg": float(np.degrees(np.angle(total_det))),
            "det_total_real_after_branch_sign": float(total_det.real),
            "reported_lepton_delta_check": pmns_info["delta_from_j_and_moduli_deg"]}


def main():
    data200 = json.loads((ROOT / "2026-12-11-iter200" / "output-holdout.txt").read_text())
    data201 = json.loads((ROOT / "2026-12-11-iter201" / "output-phase.txt").read_text())
    checks = []
    for ci, component in enumerate(data200):
        left = INV["up_rotation"](component["signs"])
        align = int(component["alignment"] == "120")
        for key in ("0_0_min", "0_0_max", "0_1_min", "0_1_max"):
            row = component["extrema"][key]
            if row is None:
                continue
            independent = observe(np.array([row["physical_inputs"]]), left, align,
                                  component["operator"])
            checks.append({"iter": 200, "component": ci, "key": key,
                           "reported_delta_deg": row["lepton"][0],
                           "reported_mee_meV": row["lepton"][1], **independent})

    low, high = INV["LOW"], INV["HIGH"]
    for ci, component in enumerate(data201):
        left = INV["up_rotation"](component["signs"])
        align = int(component["alignment"] == "120")
        for row in component["fits"]:
            unit = np.array(row["unit_coordinates"])
            eta = (unit[7] * 2 - 1) * np.pi
            _, physical, _ = INV["evaluate"](unit[None, :7], left, align,
                                              component["mirror"], component["operator"],
                                              np.array([eta]))
            independent = observe(physical, left, align, component["operator"], eta)
            checks.append({"iter": 201, "component": ci, "seed": row["seed"],
                           "eta_deg": row["eta_degrees"],
                           "reported_delta_deg": row["delta"],
                           "reported_mee_meV": row["mee_meV"], **independent})
    data206 = json.loads((ROOT / "2026-12-11-iter206" / "output-conditioned.txt").read_text())
    for ci, component in enumerate(data206):
        left = INV["up_rotation"](component["signs"])
        witnesses = [row for row in component["runs"]
                     if row["half"] == 1 and row["rank"] < 1 and row["valid"]]
        best = min(witnesses, key=lambda row: row["rank"])
        independent = observe(np.array([best["physical_inputs"]]), left,
                              int(component["alignment"] == "120"), component["operator"])
        independent.update(forward_gate_and_determinant(
            np.asarray(best["physical_inputs"]), left,
            int(component["alignment"] == "120"), component["operator"],
            component["signs"]))
        checks.append({"iter": 206, "component": ci, "seed": best["seed"],
                       "branch": best["root"], "recorded_rank": best["rank"],
                       "recorded_gate": best["gate"],
                       "reported_delta_deg": best["lepton"][0],
                       "reported_mee_meV": best["lepton"][1],
                       "recorded_delta_deg": best["lepton"][0],
                       "recorded_mee_meV": best["lepton"][1], **independent})
    data202 = json.loads((ROOT / "2026-12-11-iter202" / "output-path-continuation.json").read_text())
    for ci, component in enumerate(data202["components"]):
        left = INV["up_rotation"](component["signs"])
        endpoint_rows = [rows[-1] for rows in component["paths"].values()
                         if rows[-1]["scale"] == 0.0 and rows[-1]["eligible"]]
        best = min(endpoint_rows, key=lambda row: row["gate"])
        alignment = int(component["alignment"] == "120")
        # 198's reverse geometry is used only to map the saved unit inputs to
        # physical y,z,r,beta,phi,rnu,alpha; all observables are recomputed here.
        _, model, _ = INV["evaluate"](
            np.asarray(best["unit_coordinates"][:7])[None, :], left, alignment,
            component["mirror"], component["operator"], np.array([0.0]))
        point = model[0]
        independent = observe(model, left, alignment, component["operator"], 0.0)
        independent.update(forward_gate_and_determinant(
            point, left, alignment, component["operator"], component["signs"], 0.0))
        checks.append({"iter": 202, "component": ci, "seed": best["seed"],
                       "reported_gate": best["gate"],
                       "reported_delta_deg": best["delta_degrees"],
                       "reported_mee_meV": best["mee_meV"], **independent})
    for row in checks:
        assert abs(row["jq_quartet_12"] - row["jq_quartet_23"]) < 1e-14
        assert abs(row["delta_from_j_and_moduli_deg"] - row["reported_delta_deg"]) < 1e-8
        assert abs(row["mee_meV"] - row["reported_mee_meV"]) < 1e-8
        assert row["unitarity_max"] < 1e-12 and row["takagi_offdiag_max"] < 1e-12
        if row["iter"] == 206:
            assert abs(row["independent_gate"] - row["recorded_gate"]) < 1e-9
            assert abs(row["det_total_argument_after_branch_sign_deg"]) < 1e-8
        if row["iter"] == 202:
            assert abs(row["independent_gate"] - row["reported_gate"]) < 1e-9
    (HERE / "audit-results.json").write_text(json.dumps(checks, indent=2) + "\n")
    print(json.dumps([row for row in checks if row["iter"] in (202, 206)], indent=2))


if __name__ == "__main__":
    main()
