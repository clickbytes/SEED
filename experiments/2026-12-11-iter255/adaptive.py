"""Adaptive interval coverage of the larger fixed-normalization E17 boxes."""
import contextlib
import heapq
import io
import json
import math
import runpy
import time
from itertools import count
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(ROOT / "2026-12-11-iter253/angle_box.py"))
I, dec = engine["I"], engine["dec"]
phase_trig, product = engine["phase_trig"], engine["product"]
solar_range, interval_mass = engine["solar_range"], engine["interval_mass"]
mass3 = engine["mass3"]
low_edge, upper_edge = dec("2.999").lo, dec("3.001").hi


def whole(center, width, frac):
    a, d = dec(center), dec(width)*frac
    return I((a-d).lo, (a+d).hi)


def bound(box, frac):
    r, atm, reactor, delta_shift = box
    cs, sn = phase_trig(delta_shift)
    solar = solar_range(atm, reactor, cs, frac)
    if solar is None:
        return None
    tau3 = (1-atm)*(1-reactor)
    pref = solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()
    vt2 = (-(1-solar).sqrt()*atm.sqrt()-pref*cs, -pref*sn)
    e2 = product((cs, sn), (vt2[0], -vt2[1]))
    left = product(e2, e2)
    A0, B = mass3*solar*(1-reactor), mass3*reactor
    lo_branch = interval_mass(r, 1, tau3, left, A0, B)
    hi_branch = interval_mass(r, -1, tau3, left, A0, B)
    return lo_branch, hi_branch


def excess(pair):
    return -math.inf if pair is None else max(pair[0].hi-low_edge, upper_edge-pair[1].lo)


def split(box, axis):
    l, h = box[axis].lo, box[axis].hi
    mid = (l+h)/2
    if not l < mid < h:
        return ()
    return tuple(box[:axis]+(interval,)+box[axis+1:] for interval in (I(l, mid), I(mid, h)))


def certify(frac):
    first = (I(dec(".0290").lo, dec(".0308").hi), whole(".447", ".0001", frac),
             whole(".02270457184752106", ".00001", frac), whole("0", ".1", frac))
    serial, start = count(), time.monotonic()
    initial = bound(first, frac)
    queue = [(-excess(initial), next(serial), 0, first, initial)]
    bands = [[math.inf, -math.inf], [math.inf, -math.inf]]
    tried, covered, empty, depth_max = 1, 0, 0, 0
    while queue and tried < 25000 and time.monotonic()-start < 45:
        _, _, depth, box, pair = heapq.heappop(queue)
        depth_max = max(depth_max, depth)
        if pair is None:
            empty += 1
            continue
        if excess(pair) < 0:
            covered += 1
            for i, b in enumerate(pair):
                bands[i] = [min(bands[i][0], b.lo), max(bands[i][1], b.hi)]
            continue
        choices = []
        for axis in range(4):
            children = split(box, axis)
            if not children:
                continue
            candidate = [(child, bound(child, frac)) for child in children]
            tried += len(candidate)
            choices.append((max(excess(limits) for _, limits in candidate), axis, candidate))
        if not choices:
            heapq.heappush(queue, (-excess(pair), next(serial), depth, box, pair))
            break
        for child, limits in min(choices)[2]:
            heapq.heappush(queue, (-excess(limits), next(serial), depth+1, child, limits))
    return {"fraction": frac, "certified": not queue, "boxes_evaluated": tried,
            "safe_leaf_boxes": covered, "empty_leaf_boxes": empty, "max_used_depth": depth_max,
            "unfinished_boxes": len(queue), "covered_lower_meV": bands[0],
            "covered_upper_meV": bands[1], "wall_seconds": time.monotonic()-start}


control = json.loads((ROOT / "2026-12-11-iter235" / "output-interior.txt")
                     .read_text(encoding="utf-8-sig"))["best"]
assert control["verified"] and 2.999 <= control["mass_meV"] <= 3.001
assert .029 <= control["physical"][5] <= .0308 and control["gate"] <= 1 and control["physical"][2] <= 2
print(json.dumps({"enclosures": [certify(frac) for frac in (.5, .75, .85)],
                  "attained_angular_width_upper_bound": max(abs(r) for r in control["scaled_residuals"]),
                  "upper_bound_witness_mass_meV": control["mass_meV"]}, indent=2))
