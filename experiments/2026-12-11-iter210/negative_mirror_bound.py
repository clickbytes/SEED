"""Conservative full-box bound on r_B for the negative-cosine mirror branch.

Iteration 210 / probe 249. The box is the five reconstruction inputs
(k, R_CKM, r_d, y, z) from iter198; r_nu and alpha do not enter the
reconstructed rank-one factor. The calculation deliberately inflates the
maximized S and deflates the final lower bound to absorb floating-point error.
"""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
INV = runpy.run_path(str(ROOT / "experiments/2026-12-11-iter198/inverse_factor.py"))
PAD = 1e-12
SAMPLE_N = 25000


def affine_s2_corners(up_left):
    ckm = up_left.conj().T
    a, b = ckm[:, 0].imag, ckm[:, 1].real
    coeff = np.array([[a[0] ** 2 - b[0] ** 2, -2 * a[0] * b[0]],
                      [b[2] ** 2 - a[2] ** 2, 2 * a[2] * b[2]]])
    td_coefficient = a[2] ** 2 + b[2] ** 2
    rows = []
    for k, r_ckm in product((INV["LOW"][0], INV["HIGH"][0]),
                            (INV["LOW"][1], INV["HIGH"][1])):
        td2 = td_coefficient * r_ckm**2 / (1 + r_ckm**2)
        s2, x = np.linalg.solve(coeff, np.array([k * k - b[0] ** 2,
                                                td2 - a[2] ** 2]))
        rows.append({"k": float(k), "R_CKM": float(r_ckm),
                     "t_d_squared": float(td2), "s_squared": float(s2),
                     "x": float(x)})
    return rows


def exact_r_and_geometry(inputs, up_left, mirror=-1):
    model, _, geometry_valid = INV["reconstruct"](inputs, up_left, mirror)
    return model[:, 2], geometry_valid


def bound_for_signs(signs):
    up_left = INV["up_rotation"](signs)
    corners = affine_s2_corners(up_left)
    s2_max_raw = max(row["s_squared"] for row in corners)
    # Inflate S upward and hence H22 downward. For valid points, 0 <= s² <= 1.
    s2_max = min(1.0, s2_max_raw + PAD)
    rd_min, rd_max = float(INV["LOW"][2]), float(INV["HIGH"][2])
    y_max, z_min = float(INV["HIGH"][3]), float(INV["LOW"][4])
    s_max_raw = s2_max * (1 - rd_min**2)
    s_max = min(1.0, s_max_raw + PAD)
    h22_min = max(0.0, 1 - s_max - PAD)
    factor_raw = h22_min * z_min / (rd_max * y_max)
    factor = max(0.0, factor_raw * (1 - PAD))
    r_lower = float(np.sqrt(max(0.0, factor * factor - 1)))

    # Deterministic random and box-corner checks against the exact eigensystem.
    rng = np.random.default_rng(21000 + (signs[0] == -1) * 2 + (signs[1] == -1))
    random_inputs = INV["LOW"] + (INV["HIGH"] - INV["LOW"]) * rng.random((SAMPLE_N, 7))
    random_r, random_valid = exact_r_and_geometry(random_inputs, up_left)
    corners5 = []
    for bits in product((0, 1), repeat=5):
        row = np.zeros(7)
        for col, bit in zip((0, 1, 2, 3, 4), bits):
            row[col] = (INV["LOW"] if bit == 0 else INV["HIGH"])[col]
        row[5], row[6] = 0.0290, 0.0
        corners5.append(row)
    corner_r, corner_valid = exact_r_and_geometry(np.asarray(corners5), up_left)
    valid_r = np.concatenate((random_r[random_valid], corner_r[corner_valid]))
    if not len(valid_r):
        sample_min = None
        max_bound_violation = None
    else:
        sample_min = float(valid_r.min())
        max_bound_violation = float(max(0.0, r_lower - sample_min))
        assert r_lower <= sample_min + 1e-9

    return {
        "signs": list(signs), "mirror": -1,
        "s2_corner_values": corners,
        "s2_max_raw": float(s2_max_raw), "s2_max_padded": float(s2_max),
        "r_d_min": rd_min, "r_d_max": rd_max, "y_max": y_max, "z_min": z_min,
        "S_max_raw": float(s_max_raw), "S_max_padded": float(s_max),
        "H22_lower_padded": float(h22_min),
        "lambda_ratio_lower_padded": float(factor),
        "r_B_lower_bound": r_lower,
        "certifies_r_B_gt_2": bool(r_lower > 2.0),
        "random_draws": SAMPLE_N, "geometry_valid_random_draws": int(random_valid.sum()),
        "geometry_valid_box_corners": int(corner_valid.sum()),
        "minimum_sampled_exact_r_B": sample_min,
        "sampled_bound_violation": max_bound_violation,
    }


def main():
    results = [bound_for_signs(signs) for signs in product((1, -1), repeat=2)]
    out = {
        "iteration": 210, "probe": 249,
        "claim": "For every geometry-valid point in the iter198 input box, mirror=-1 implies r_B > 2.",
        "derivation": [
            "s² is affine in k² and t_d²; t_d² is monotone in R_CKM, so max(s²) is attained at one of four (k,R_CKM) corners.",
            "For valid geometry S=s²(1-r_d²) <= s²_max(1-r_d_min²), hence H22=1-S >= 1-S_max.",
            "Negative mirror and r_d<1 give Re(H12)<=0, so G11 >= H22/y² and lambda_max(G)>=G11.",
            "det(G)=r_d²/(y²z²), and r_B²=lambda_max(G)²/det(G)-1; using box extrema gives the reported uniform lower bound.",
        ],
        "outward_padding": PAD,
        "results": results,
        "conclusion": all(row["certifies_r_B_gt_2"] for row in results),
    }
    path = Path(__file__).with_name("output-negative-mirror-bound.json")
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
