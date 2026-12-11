"""Re-certify the geometric mask on simultaneous z and CKM width stresses."""
from itertools import product
import json
import math
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter244" / "robust_mask.py"))
GEOMETRY, INV, Q, BOUND = (PREVIOUS[name] for name in ("GEOMETRY", "INV", "Q", "BOUND"))
PAD = 1e-12
OPERATORS = [tuple(row["clebsches"]) for row in BOUND["CATALOGUE"]["results"]]
T_ZERO = [op for op in OPERATORS if op[0] == op[1]]
SPECIAL = [op for op in OPERATORS if op[0] < op[1]]
OPPOSITE = [op for op in OPERATORS if op[0] > op[1]]
assert len(T_ZERO) == 2 and len(SPECIAL) == 3 and len(OPPOSITE) == 24


def intervals(width):
    a, b = INV["LOW"][:2], INV["HIGH"][:2]
    middle, half = (a+b)/2, (b-a)/2
    return middle-width*half, middle+width*half


def geometry(left):
    ckm = left.conj().T
    a, b = ckm[:, 0].imag, ckm[:, 1].real
    matrix = np.array([[a[0]**2-b[0]**2, -2*a[0]*b[0]],
                       [b[2]**2-a[2]**2, 2*a[2]*b[2]]])
    return a, b, matrix


def px(geometry_inputs, k, ratio):
    a, b, matrix = geometry_inputs
    td2 = (a[2]**2+b[2]**2)*ratio**2/(1+ratio**2)
    return np.linalg.solve(matrix, np.stack((k*k-b[0]**2, td2-a[2]**2)))


def certify(width, floor):
    low, high = intervals(width)
    assert min(low) > 0
    rd_low, rd_high = INV["LOW"][2], INV["HIGH"][2]
    rows = []
    for sign in product((1, -1), repeat=2):
        source = geometry(INV["up_rotation"](sign))
        corners = []
        for k, ratio in product((low[0], high[0]), (low[1], high[1])):
            p, x = px(source, k, ratio)
            corners.append({"k": k, "R_CKM": ratio, "s_squared": p, "x": x})
        lo, hi = PREVIOUS["boxes"](corners)
        p_lo, p_hi = lo[..., 0], hi[..., 0]
        x_hi = np.maximum(abs(lo[..., 1]), abs(hi[..., 1]))
        assert p_lo.min() > 0 and p_hi.max() < 1
        h11_upper = rd_high**2+p_hi*(1-rd_high**2)+PAD
        radicand_lower = p_lo*(1-p_hi)-x_hi*x_hi-PAD
        h12_lower = (1-rd_high**2)*np.sqrt(np.maximum(radicand_lower, 0))-PAD
        vertex = np.max(h11_upper / h12_lower)+PAD if h12_lower.min() > 0 else None
        exceptional = [{"operator": op, "upper_z": float((op[1]-op[0])/op[1]*vertex) if vertex else None}
                       for op in SPECIAL]
        h22_lower = 1-p_hi.max()*(1-rd_low*rd_low)-PAD
        mirror_lower = math.sqrt(max(0, (h22_lower*floor/(rd_high*INV["HIGH"][3]))**2-1))-PAD
        h_max = float(h11_upper.max())
        c_max = max(float(z*z*h_max+y*y-y*z*BOUND["QMIN"]+PAD) for _, y, z in OPPOSITE)
        traces = [dict(BOUND["q_trace_interval"](op, {"r_d_min": rd_low, "r_d_max": rd_high,
                                                     "H11_max_padded": h_max}), operator=op)
                  for op in T_ZERO]
        passes = (mirror_lower > 2 and c_max < 0 and
                  all(t["intersects_registered_Q"] is False for t in traces) and
                  all(t["upper_z"] is not None and t["upper_z"] < floor for t in exceptional))
        rows.append({"signs": sign, "h11_upper": h_max, "negative_mirror_lower": mirror_lower,
                     "maximum_quadratic_constant_upper": c_max, "equal_coefficient_traces": traces,
                     "exceptional_smaller_root_ceilings": exceptional, "all_exclusions_certified": passes})
    certified = all(row["all_exclusions_certified"] for row in rows)
    return {"ckm_half_width_factor": width, "z_floor": floor, "ckm_low": low.tolist(),
            "ckm_high": high.tolist(), "mask_216_certified": certified,
            "largest_exceptional_ceiling": max((b["upper_z"] for r in rows
                                                for b in r["exceptional_smaller_root_ceilings"]
                                                if b["upper_z"] is not None), default=None), "signed_boxes": rows}


def controls(box):
    rng = np.random.default_rng(24801)
    base = rng.random((2048, 7))
    corners = np.broadcast_to(np.full(7, .5), (16, 7)).copy()
    corners[:, [0, 1, 2, 4]] = list(product((0, 1), repeat=4))
    unit = np.vstack((base, corners))
    out = []
    for bound in box["signed_boxes"]:
        left = INV["up_rotation"](bound["signs"])
        low, high = Q["LOW"].copy(), Q["HIGH"].copy()
        low[:2], high[:2] = box["ckm_low"], box["ckm_high"]
        points = low + unit*(high-low)
        p, x = px(geometry(left), points[:, 0], points[:, 1])
        h11 = points[:, 2]**2+p*(1-points[:, 2]**2)
        assert h11.max() <= bound["h11_upper"]
        checks = []
        for row in bound["exceptional_smaller_root_ceilings"]:
            roots, real = Q["roots"](points, left, 1, row["operator"])
            maximum = float(roots[real, 0].max()) if real.any() else None
            if maximum is not None and row["upper_z"] is not None:
                assert maximum <= row["upper_z"]
            checks.append({"operator": row["operator"], "largest_sampled_smaller_z": maximum,
                           "sampled_smaller_z_at_or_above_floor": int(np.count_nonzero(real & (roots[:,0] >= box["z_floor"])))})
        low[4], high[4] = box["z_floor"], INV["HIGH"][4]
        physical = low + unit*(high-low)
        mixing, valid = GEOMETRY["exact_r_and_geometry"](physical, left)
        assert valid.any() and mixing[valid].min() >= bound["negative_mirror_lower"]-1e-9
        out.append({"signs": bound["signs"], "points": len(unit), "geometry_valid_negative_mirror": int(valid.sum()),
                    "smallest_sampled_negative_mirror_mixing": float(mixing[valid].min()), "root_checks": checks})
    return out


def main():
    baseline = certify(1, .13)
    assert baseline["mask_216_certified"]
    scan = [certify(width, .12) for width in (.9, 1, 1.10, 1.25, 1.50, 2, 3)]
    assert scan[1]["mask_216_certified"]
    passing = [box for box in scan if box["mask_216_certified"]]
    failing = [box for box in scan if not box["mask_216_certified"]]
    lower = passing[-1]
    upper = failing[0] if failing else None
    bisection = []
    if upper and lower["ckm_half_width_factor"] < upper["ckm_half_width_factor"]:
        for _ in range(12):
            trial = certify((lower["ckm_half_width_factor"]+upper["ckm_half_width_factor"])/2, .12)
            bisection.append(trial)
            if trial["mask_216_certified"]:
                lower = trial
            else:
                upper = trial
    destination = HERE / "output-width.json"
    destination.write_text(json.dumps({"baseline": baseline, "scan": scan, "bisection": bisection,
                                       "largest_certified": lower, "first_uncertified": upper,
                                       "controls_certified": controls(lower),
                                       "controls_uncertified": controls(upper) if upper else None},
                                      indent=2)+"\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
