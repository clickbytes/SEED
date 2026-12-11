"""Reproduce the original catalogue mask after a predeclared lower-z extension."""
from itertools import product
import json
import math
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
GEOMETRY = runpy.run_path(str(ROOT / "2026-12-11-iter210" / "negative_mirror_bound.py"))
INV = GEOMETRY["INV"]
BOUND = runpy.run_path(str(ROOT / "2026-12-11-iter212" / "interval_quadratics.py"))
Q = BOUND["Q206"]
PAD = 1e-12


def load(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def boxes(corners):
    ordered = sorted(corners, key=lambda row: (row["k"], row["R_CKM"]))
    xy = np.array([[r["s_squared"], r["x"]] for r in ordered])
    origin, d_v, d_u = xy[0], xy[1]-xy[0], xy[2]-xy[0]
    np.testing.assert_allclose(xy[3], origin + d_u + d_v, rtol=0, atol=PAD)
    grid = np.linspace(0, 1, 65)
    values = origin + grid[:, None, None]*d_u + grid[None, :, None]*d_v
    cells = np.stack((values[:-1,:-1], values[1:,:-1], values[:-1,1:], values[1:,1:]))
    return cells.min(axis=0)-PAD, cells.max(axis=0)+PAD


def sign_bounds(signs, operators):
    left = INV["up_rotation"](signs)
    corners = GEOMETRY["affine_s2_corners"](left)
    low, high = boxes(corners)
    rd_low, rd_high = INV["LOW"][2], INV["HIGH"][2]
    p_low, p_high = low[..., 0], high[..., 0]
    x_max = np.maximum(abs(low[..., 1]), abs(high[..., 1]))
    h11_upper = rd_high**2+p_high*(1-rd_high**2)+PAD
    radicand_lower = p_low*(1-p_high)-x_max**2-PAD
    assert 0 < p_low.min() <= p_high.max() < 1 and radicand_lower.min() > 0
    h12_lower = (1-rd_high**2)*np.sqrt(radicand_lower)-PAD
    assert h12_lower.min() > 0
    vertex_ratio = np.max(h11_upper / h12_lower) + PAD
    h22_lower = 1-p_high.max()*(1-rd_low*rd_low)-PAD
    mirror_sat_floor = math.sqrt(5)*rd_high*INV["HIGH"][3]/h22_lower + PAD

    tests = []
    rng = np.random.default_rng(24400 + (signs[0] == -1)*2 + (signs[1] == -1))
    unit = rng.random((2048, 7))
    conditioned = Q["LOW"] + unit*(Q["HIGH"]-Q["LOW"])
    for op in operators:
        roots, real = Q["roots"](conditioned, left, 1, op)
        ceiling = (op[1]-op[0])/op[1]*vertex_ratio
        assert np.all(roots[real, 0] <= ceiling)
        tests.append({"operator": op, "smaller_root_upper_z": float(ceiling),
                      "real_controls": int(real.sum()),
                      "largest_sampled_smaller_z": float(roots[real, 0].max()) if real.any() else None})
    for floor in (0.13, 0.12):
        bounds = INV["LOW"].copy()
        bounds[4] = floor
        points = bounds + unit*(INV["HIGH"]-bounds)
        r, valid = GEOMETRY["exact_r_and_geometry"](points, left)
        mixing_lower = math.sqrt((h22_lower*floor/(rd_high*INV["HIGH"][3]))**2-1)
        assert valid.any() and r[valid].min() >= mixing_lower-1e-9 and mixing_lower > 2
        tests.append({"z_floor": floor, "negative_mirror_mixing_lower": mixing_lower,
                      "negative_mirror_sample_min": float(r[valid].min()),
                      "valid_controls": int(valid.sum())})
    return {"signs": signs, "vertex_ratio_upper": float(vertex_ratio),
            "negative_mirror_critical_floor": float(mirror_sat_floor), "checks": tests}


def main():
    original = load(220, "output-vertex.json")
    coarse = {tuple(row["operator"]): row["z_max"] for row in original["z_ceilings"]}
    operators = list(coarse)
    rows = [sign_bounds(signs, operators) for signs in product((1, -1), repeat=2)]
    tightened = {op: max(check["smaller_root_upper_z"] for row in rows
                         for check in row["checks"] if check.get("operator") == op) for op in operators}
    old_counts = load(212, "output-interval-quadratics.json")["summary"]
    assert old_counts["cx_equals_cy"] == 2 and old_counts["classes_pruned_one_root_all_signs"] == 24
    mirror = max(row["negative_mirror_critical_floor"] for row in rows)
    thresholds = [{"operator": op, "coarse_z_upper": coarse[op], "tightened_z_upper": tightened[op]}
                  for op in operators]
    floors = [{"floor": floor, "retained": original["remaining_at_most"]+8*sum(bound >= floor for bound in tightened.values())}
              for floor in (0.13, 0.12)]
    assert floors[0]["retained"] == original["remaining_at_most"] and mirror < .12
    output = HERE / "output-mask.json"
    output.write_text(json.dumps({"thresholds": thresholds, "negative_mirror_critical_floor": mirror,
                                  "sufficient_common_floor_strictly_greater_than": max(mirror, max(tightened.values())),
                                  "floors": floors, "per_sign": rows}, indent=2)+"\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
