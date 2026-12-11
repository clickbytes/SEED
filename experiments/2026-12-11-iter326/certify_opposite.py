"""Outward certificate for the remaining (-,+) branch."""
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ENGINE = runpy.run_path(str(ROOT / "2026-12-11-iter319" / "certify_same_sign.py"))
I, dec = ENGINE["I"], ENGINE["dec"]
SOLAR = ENGINE["solar_bounds"]
MASS, SPECTRAL = ENGINE["mass"], ENGINE["spectral"]
CS, SN = ENGINE["CS"], ENGINE["SN"]


def trig(spread):
    if not spread:
        return CS, SN
    radians = I(-dec(spread).hi, dec(spread).hi)*dec("3.1415926535897932384626433832795")/180
    upper = max(abs(radians.lo), abs(radians.hi))
    radius = I(upper)
    err = (radius.square()*radius/6).hi
    sin = radians+I(-err, err)
    cos = I((1-radius.square()/2).lo, 1)
    return CS*cos-SN*sin, SN*cos+CS*sin


def use_trig(pair):
    MASS.__globals__.update(CS=pair[0], SN=pair[1])
    SOLAR.cache_clear()


def physical_mass_pair(box):
    r, a, e = (I(*interval) for interval in box)
    solar = SOLAR(a.lo, a.hi, e.lo, e.hi)
    if solar is None:
        return None, "solar"
    first, second = SPECTRAL(r,a,e,0), SPECTRAL(r,a,e,1)
    if first is None or second is None:
        return None, "nonphysical"
    return (MASS(r,solar,a,e,(first[0],-first[1])), MASS(r,solar,a,e,second)), None


def certify(spread, scalar=False):
    use_trig(trig(spread))
    todo = [(ENGINE["DOMAIN"], 0)]
    stats = Counter()
    min_gap = math.inf
    max_depth = 0
    while todo and stats["visited"] < 100000:
        box, depth = todo.pop()
        stats["visited"] += 1
        max_depth = max(max_depth, depth)
        pair, reason = physical_mass_pair(box)
        if pair is None:
            stats[reason] += 1
            continue
        a, b = pair
        difference = a-b
        if difference.hi < 0:
            stats["dominance_120"] += 1
            min_gap = min(min_gap, -difference.hi)
            continue
        if difference.lo > 0:
            stats["dominance_102"] += 1
            min_gap = min(min_gap, difference.lo)
            continue
        if scalar:
            permitted = ENGINE["MASS_REQUIRED"]
            if max(a.lo,b.lo,permitted.lo) > min(a.hi,b.hi,permitted.hi):
                stats["scale"] += 1
                continue
        axis = (1, 0, 1, 2)[depth % 4]
        lo, hi = box[axis]
        mid = (lo+hi)/2
        todo.extend((box[:axis]+(interval,)+box[axis+1:], depth+1) for interval in ((lo,mid),(mid,hi)))
    return {"phase_spread_degrees": spread or "0", "used_scalar_scale_filter": scalar,
            "counts": dict(stats), "maximum_depth": max_depth, "unresolved": len(todo),
            "unresolved_examples": todo[:10],
            "conservative_direct_gap_meV": None if todo or not math.isfinite(min_gap) or stats["scale"] else min_gap}


def validate():
    f = Fraction
    target_lo, target_hi = f("2.95451631687"), f("3.03893106879")
    exact_lo2, exact_hi2 = 9*f(".002514")/f(".002592"), 9*f(".002514")/f(".002450")
    assert target_lo**2 < exact_lo2 < exact_hi2 < target_hi**2
    assert f.from_float(ENGINE["MASS_REQUIRED"].lo)**2 < exact_lo2
    assert exact_hi2 < f.from_float(ENGINE["MASS_REQUIRED"].hi)**2
    band = trig("0.1")
    for angle in (254.9,255,255.1):
        assert band[0].lo <= math.cos(math.radians(angle)) <= band[0].hi
        assert band[1].lo <= math.sin(math.radians(angle)) <= band[1].hi
    use_trig(trig(None))
    samples = runpy.run_path(str(ROOT / "2026-12-11-iter314" / "all_intrinsic_pairs.py"))
    count = 0
    for e in samples["REACTORS"]:
        for r in (.029, .0299, .0308):
            for a in (.44,.45,.46,.47,.48,.49,.5):
                values = [samples["masses"](r,a,e,align)[sign][0][0]
                          for align, sign in ((0,-1),(1,1))]
                if not all(math.isfinite(x) for x in values):
                    continue
                box = tuple((dec(str(x)).lo, dec(str(x)).hi) for x in (r,a,e))
                observed, _ = physical_mass_pair(box)
                assert observed and all(pos.lo-1e-10 <= v <= pos.hi+1e-10
                                        for v,pos in zip(values, observed))
                assert values[0] < values[1]
                count += 1
    return {"point_controls": count, "analytical_exact_mass_endpoint_inequalities": True,
            "float_enclosures_outerness_rechecked_by_rational_squaring": True,
            "finite_trig_intervals": [[v.lo,v.hi] for v in band]}


if __name__ == "__main__":
    controls = validate()
    attempts = []
    for spread in (None, "0.1"):
        trial = certify(spread)
        attempts.append(trial)
        if trial["unresolved"]:
            attempts.append(certify(spread, True))
    path = HERE / "output-opposite-certificate.json"
    path.write_text(json.dumps({"controls": controls, "attempts": attempts}, indent=2)+"\n", encoding="utf-8")
    print(path)
