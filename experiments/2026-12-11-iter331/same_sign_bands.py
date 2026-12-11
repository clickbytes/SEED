"""Reproduce the two separately scoped same-sign finite-phase audits."""
from collections import Counter
from functools import lru_cache
import json
import math
from itertools import product
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
B = runpy.run_path(str(ROOT / "2026-12-11-iter319" / "certify_same_sign.py"))
GRID = runpy.run_path(str(ROOT / "2026-12-11-iter314" / "all_intrinsic_pairs.py"))
I, dec = B["I"], B["dec"]
PI = dec("3.1415926535897932384626433832795")
BANDS = (("254.9","255.1"), ("256.25","257.5"))
CS, SN = B["CS"], B["SN"]


@lru_cache(maxsize=16384)
def trig(lo, hi):
    a = (I(lo, hi)-255)*PI/180

    def at(x):
        x = I(x)
        p = x.square()
        sin = x*(1-p/6+p.square()/120-p.square()*p/5040)
        cos = 1-p/2+p.square()/24-p.square()*p/720+p.square().square()/40320
        # Both formulas are Taylor polynomials through degree 8.
        err = ((I(abs(x.lo)+abs(x.hi))/2).square().square().square()*abs(x.lo)/362880).hi
        return sin+I(-err,err), cos+I(-err,err)

    sin = I(at(a.lo)[0].lo, at(a.hi)[0].hi)
    if a.lo <= 0 <= a.hi:
        cos = I(min(at(a.lo)[1].lo, at(a.hi)[1].lo), 1)
    else:
        cos = I(at(max(abs(a.lo),abs(a.hi)))[1].lo, at(min(abs(a.lo),abs(a.hi)))[1].hi)
    return CS*cos-SN*sin, SN*cos+CS*sin


def use_trig(pair):
    B["MASS_REQUIRED"]  # Verify the original scale-band constant is in scope.
    g = B["mass"].__globals__
    if g["CS"] is not pair[0] or g["SN"] is not pair[1]:
        g.update(CS=pair[0], SN=pair[1])
        B["solar_bounds"].cache_clear()


def certify(band):
    piece = np.linspace(dec(band[0]).lo, dec(band[1]).hi, 5)
    pending = [(B["DOMAIN"]+((lo,hi),), 0, {-1,1}) for lo,hi in zip(piece[:-1],piece[1:])]
    counts = Counter()
    depth_max = 0
    axis_cycle = (1,0,1,2,1,3)
    while pending and counts["visited"] < 120000:
        box, depth, scope = pending.pop()
        counts["visited"] += 1
        depth_max = max(depth_max, depth)
        use_trig(trig(*box[-1]))
        remains, why = B["prune"](box[:-1], scope)
        if not remains:
            counts[why] += 1
            continue
        axis = axis_cycle[depth % len(axis_cycle)]
        lo, hi = box[axis]
        mid = (lo+hi)/2
        pending.extend((box[:axis]+(interval,)+box[axis+1:], depth+1, remains)
                       for interval in ((lo,mid),(mid,hi)))
    return {"visited": counts["visited"], "pruning": dict(counts), "max_depth": depth_max,
            "certified": not pending, "unresolved_boxes": [[box,depth,sorted(flags)] for box,depth,flags in pending]}


def scan(band):
    phase_grid = np.linspace(*map(float, band), 5)
    ratio_grid = np.linspace(.029, .0308, 7)
    reactor_grid = np.linspace(.02135,.0222,7)
    atms = np.linspace(*GRID["LIMITS"][:, 1], 257)
    prev, mass = GRID["PREVIOUS"]["masses"], GRID["masses"]
    stats = {sign: {"roots": 0, "minimum_scale": None, "maximum_scale": None, "scalar_hits": 0} for sign in (-1,1)}
    hits = []
    for phase,r,e in product(phase_grid, ratio_grid, reactor_grid):
        g = mass.__globals__
        g["CP"] = np.exp(1j*np.deg2rad(phase))
        pre = [mass(r, atms, e, align) for align in (0,1)]
        for sign, row in stats.items():
            diff = pre[0][sign][0]-pre[1][sign][0]
            def f(a):
                return (mass(r,a,e,0)[sign][0]-mass(r,a,e,1)[sign][0])[0]
            for idx in np.flatnonzero(diff[:-1]*diff[1:] < 0):
                a = brentq(f, atms[idx], atms[idx+1], xtol=1e-14)
                x, s = mass(r,a,e,0)[sign]
                y, t = mass(r,a,e,1)[sign]
                assert abs(x[0]-y[0]) < 1e-8
                scale = .002514*(3/x[0])**2
                row["roots"] += 1
                row["minimum_scale"] = min(row.get("minimum_scale") or math.inf, scale)
                row["maximum_scale"] = max(row.get("maximum_scale") or -math.inf, scale)
                if not .002450 <= scale <= .002592:
                    continue
                prev.__globals__.update(atm=a, reactor=e)
                independently = [prev(r, phase, alignment)[sign]*np.sqrt(scale/.002514) for alignment in (0,1)]
                assert max(abs(m-3) for m in independently) < 1e-9
                row["scalar_hits"] += 1
                hits.append({"phase": phase, "ratio": r, "reactor_sin2": e, "atmospheric_sin2": a,
                             "solar_sin2": float(g["solar"](a,e)), "scale_eV2": scale,
                             "scalar_IC23": bool(.002454 <= scale <= .002592),
                             "scalar_IC24": bool(.002450 <= scale <= .002576),
                             "signs": [sign,sign], "signed_invariants": [float(s[0].imag), float(t[0].imag)],
                             "independent_mass_meV": independently})
    return stats, hits


def main():
    rows = []
    for band in BANDS:
        statistics, positive = scan(band)
        rows.append({"phase_band_degrees": band, "scan_counts": statistics,
                     "independent_scalar_window_crossings": positive,
                     "interval": None if positive else certify(band)})
    out = HERE / "output-phase-bands.json"
    out.write_text(json.dumps(rows, indent=2)+"\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
