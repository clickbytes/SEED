"""Extend the directed common-angle comparison to both physical splittings."""
import contextlib
from itertools import product as combinations
import io
import json
import math
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(ROOT / "2026-12-11-iter269/common_angles.py"))
I, dec = engine["I"], engine["dec"]
phase_trig, evaluate = engine["phase_trig"], engine["evaluate"]
solar_range, fraction_box = engine["solar_range"], engine["fraction_box"]
data = json.loads((ROOT / "2026-12-11-iter261" / "output-rectangles.txt")
                  .read_text(encoding="utf-8-sig"))
pairs = [f"{a},{b}" for a, b in combinations((1, -1), repeat=2)]


def profile(record, cells=1024):
    range_solar = I(*record["solar_eV2"])
    range_atm = I(*record["atmospheric_eV2"])
    ratio = range_solar/range_atm
    edges = np.linspace(ratio.lo, ratio.hi, cells+1)
    assert edges[0] == ratio.lo and edges[-1] == ratio.hi
    ratio_cells = []
    for rlo, rhi in zip(edges[:-1], edges[1:]):
        r = I(float(rlo), float(rhi))
        S = range_solar/r
        scale = I(max(S.lo, range_atm.lo), min(S.hi, range_atm.hi))
        if scale.lo <= scale.hi:
            ratio_cells.append((r, (scale/dec(".002514")).sqrt()))
    out = {pair: [math.inf, -math.inf] for pair in pairs}
    visited, unresolved, discarded, max_depth = 0, 0, 0, 0
    higher_cos = -math.inf
    angle_cache = {}

    def visit(r, factor, angular, depth):
        nonlocal visited, unresolved, discarded, max_depth, higher_cos
        visited += 1
        max_depth = max(depth, max_depth)
        atm, reactor, shift = angular
        key = tuple(v for interval in angular for v in (interval.lo, interval.hi))
        if key not in angle_cache:
            cs, sn = phase_trig(shift)
            angle_cache[key] = cs, sn, solar_range(atm, reactor, cs, 1)
        cs, sn, solar = angle_cache[key]
        if solar is None:
            discarded += 1
            return
        diffs, cos = evaluate(r, solar, atm, reactor, cs, sn)
        higher_cos = max(cos, higher_cos)
        scaled = {k: v*factor for k, v in diffs.items()}
        ambiguous = any(v.lo <= 0 <= v.hi for v in scaled.values())
        if ambiguous and depth < 9 and visited < 100000:
            axis = depth % 3
            original = angular[axis]
            midpoint = (original.lo+original.hi)/2
            assert original.lo < midpoint < original.hi
            for sub in (I(original.lo, midpoint), I(midpoint, original.hi)):
                visit(r, factor, angular[:axis]+(sub,)+angular[axis+1:], depth+1)
        else:
            if ambiguous:
                unresolved += 1
            for key, v in scaled.items():
                out[key] = [min(v.lo, out[key][0]), max(v.hi, out[key][1])]

    for atm_side, reactor_side, delta_side in combinations((-1, 1), repeat=3):
        angular = (fraction_box("0.447", "0.0001", 1, atm_side),
                   fraction_box("0.02270457184752106", "0.00001", 1, reactor_side),
                   fraction_box("0", "0.1", 1, delta_side))
        for r, factor in ratio_cells:
            visit(r, factor, angular, 0)
    separated = not unresolved and all(hi < 0 or lo > 0 for lo, hi in out.values())
    return {"fit_atmospheric": record["fit_atmospheric"], "width_convention": record["width_convention"],
            "ratio_domain": [ratio.lo, ratio.hi], "ratio_cells_with_nonempty_scale": len(ratio_cells),
            "visited_boxes": visited, "e17_empty_boxes": discarded, "unresolved": unresolved,
            "max_adaptive_depth": max_depth, "higher_102_cos_alpha_upper": higher_cos,
            "branch_differences_meV": out, "separated": separated,
            "gap_lower_meV": min(min(abs(lo), abs(hi)) for lo, hi in out.values()) if separated else None}


print(json.dumps({"rectangles": [profile(record) for record in data["rectangles"]]}, indent=2))
