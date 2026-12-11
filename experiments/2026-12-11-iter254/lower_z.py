"""Lower z bounds for the only retained conditioned root of every class."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STRESS = runpy.run_path(str(ROOT / "2026-12-11-iter248" / "width_stress.py"))
Q, INV = STRESS["Q"], STRESS["INV"]
OPS = STRESS["OPPOSITE"] + STRESS["SPECIAL"]
MAIN = (3, 4.5, 1/6)
PAD = 1e-12


def coefficient_bounds(left):
    source = STRESS["geometry"](left)
    low, high = INV["LOW"][:2], INV["HIGH"][:2]
    corners = []
    for k, ratio in product((low[0], high[0]), (low[1], high[1])):
        p, x = STRESS["px"](source, k, ratio)
        corners.append({"k": k, "R_CKM": ratio, "s_squared": p, "x": x})
    lo, hi = STRESS["PREVIOUS"]["boxes"](corners)
    p_lo, p_hi = lo[..., 0], hi[..., 0]
    x_lo = np.maximum(0, np.maximum(lo[..., 1], -hi[..., 1]))
    x_hi = np.maximum(abs(lo[..., 1]), abs(hi[..., 1]))
    rd_lo2, rd_hi2 = INV["LOW"][2]**2, INV["HIGH"][2]**2
    h11 = (rd_lo2+p_lo*(1-rd_lo2)-PAD, rd_hi2+p_hi*(1-rd_hi2)+PAD)
    h22 = (1-p_hi*(1-rd_lo2)-PAD, 1-p_lo*(1-rd_hi2)+PAD)
    radicand_lo = p_lo*(1-p_hi)-x_hi*x_hi-PAD
    radicand_hi = p_hi*(1-p_lo)-x_lo*x_lo+PAD
    assert h11[0].min() > 0 and radicand_lo.min() > 0
    h12 = ((1-rd_hi2)*np.sqrt(radicand_lo)-PAD, (1-rd_lo2)*np.sqrt(radicand_hi)+PAD)
    return h11, h22, h12


def lower_z(operator, h11, h22, h12):
    cx, cy, cz = operator
    q_min, q_max = Q["LOW"][4], Q["HIGH"][4]
    tr_min, tr_max = q_min+INV["LOW"][2]**2/q_min, q_max+INV["HIGH"][2]**2/q_max
    # T(Q,r_d) is increasing in both arguments on the whole input box.
    c_min = cz*cz*h11[0]+cy*cy*h22[0]-cy*cz*tr_max-PAD
    c_max = cz*cz*h11[1]+cy*cy*h22[1]-cy*cz*tr_min+PAD
    b_min = 2*cy*h12[0]-PAD
    assert b_min.min() > 0
    if cx > cy:
        # A t^2+B t=-C for t>0. Its largest admissible value comes
        # from the smallest A,B and the largest -C.
        assert c_max.max() < 0
        neg_c_max = -c_min
        lower = (cx-cy)*(b_min+np.sqrt(b_min*b_min+4*h11[0]*neg_c_max))/(2*neg_c_max)
    else:
        # If t_+<0 then A,B,C>0; rationalize t_+ to avoid cancellation.
        assert c_min.min() > 0
        d_min = b_min*b_min-4*h11[1]*c_max-PAD
        lower = (cy-cx)*(b_min+np.sqrt(np.maximum(0, d_min)))/(2*c_max)
    return lower-PAD


def points(seed):
    random = np.random.default_rng(seed).random((2048, 7))
    edges = np.full((16, 7), .5)
    edges[:, [0, 1, 2, 4]] = list(product((0, 1), repeat=4))
    return Q["LOW"] + np.vstack((random, edges))*(Q["HIGH"]-Q["LOW"])


def cell_indices(inputs):
    # k^2 and the monotone factor in t_d^2 are the affine coordinates
    # defining the cells. The linear map cancels the scale of t_d^2.
    def ratio_factor(ratio):
        return ratio**2/(1+ratio**2)
    bounds = np.array([[Q["LOW"][0]**2, ratio_factor(Q["LOW"][1])],
                       [Q["HIGH"][0]**2, ratio_factor(Q["HIGH"][1])]])
    values = np.c_[inputs[:, 0]**2, ratio_factor(inputs[:, 1])]
    transformed = (values-bounds[0])/(bounds[1]-bounds[0])
    return np.clip(np.floor(transformed*64).astype(int), 0, 63).T


def main():
    rows = []
    for i, signs in enumerate(product((1, -1), repeat=2)):
        left = INV["up_rotation"](signs)
        h11, h22, h12 = coefficient_bounds(left)
        inputs = points(25400+i)
        ci, cj = cell_indices(inputs)
        for op in OPS:
            cell_lower = lower_z(op, h11, h22, h12)
            roots, real = Q["roots"](inputs, left, 1, op)
            assert np.all(roots[real, 1] > 0)
            deficit = np.max(cell_lower[ci[real], cj[real]]-roots[real, 1], initial=0)
            assert deficit <= 1e-10
            rows.append({"operator": op, "signs": signs, "lower_z": float(cell_lower.min()),
                         "valid_controls": int(real.sum()),
                         "minimum_sampled_z": float(roots[real, 1].min()) if real.any() else None,
                         "largest_sampled_bound_violation": float(deficit)})
    class_bounds = [{"operator": op, "lower_z": min(r["lower_z"] for r in rows if r["operator"] == op)}
                    for op in OPS]
    out = {"all_classes_lower_z": min(row["lower_z"] for row in class_bounds),
           "principal_lower_z": next(row["lower_z"] for row in class_bounds if row["operator"] == MAIN),
           "certified_class_count_above_013": sum(row["lower_z"] > .13 for row in class_bounds),
           "class_bounds": class_bounds, "signed_checks": rows}
    destination = HERE / "output-lower-z.json"
    destination.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
