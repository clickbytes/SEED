"""Outward necessity test combining the solar and atmospheric scalar boxes."""
from collections import Counter, deque
import gzip
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter340" / "resume_cover.py"))
B, trig = CHECK["B"], CHECK["trig"]
I, dec, product, mass3 = (CHECK[key] for key in ("I","dec","product","mass3"))
DMA = I(dec(".002454").lo,dec(".002576").hi)
DMS = I(dec(".0000738").lo,dec(".0000762").hi)
REFERENCE = dec(".002514")
DMS_EQUIVALENT = 9*REFERENCE/DMS
BAND = (dec("256.25").lo,dec("257.5").hi)


def intersection(*args):
    lo, hi = max(x.lo for x in args), min(x.hi for x in args)
    return I(lo,hi) if lo <= hi else None


def prune(box):
    r,a,e = (I(*interval) for interval in box[:3])
    scales = intersection(DMA,DMS/r)
    if scales is None:
        return "dependent_scale"
    mm = 3*(REFERENCE/scales).sqrt()
    cs,sn = trig(*box[-1])
    CHECK["PREVIOUS"]["use_trig"]((cs,sn))
    solar = B["solar_bounds"](a.lo,a.hi,e.lo,e.hi)
    if solar is None:
        return "solar_angle"
    z1, z2 = B["spectral"](r,a,e,0), B["spectral"](r,a,e,1)
    if z1 is None or z2 is None:
        return "nonphysical"
    t3 = (1-a)*(1-e)
    t2 = I(5)/6-t3
    S = (I(5)/6)*r+(1-r)*t3
    c, k = 1+r-S, (I(5)/36)*r
    l3_1 = 4/(c+(c.square()-8*k).sqrt())
    l3_2 = 2/S
    d1 = tuple(v/(l3_1.square()*l3_1) for v in z1)
    d2 = tuple(v/(l3_2.square()*l3_2) for v in z2)
    norm_scalar = (1-r).square()*r.sqrt()*t2.square()*t3
    pref = solar.sqrt()*(1-a).sqrt()*e.sqrt()
    vt2 = (-(1-solar).sqrt()*a.sqrt()-pref*cs, -pref*sn)
    electron = product((cs,sn),(vt2[0],-vt2[1]))
    left = product(electron,electron)
    joint = product(left,(d1[0]-d2[0],d1[1]-d2[1]))[0]
    if joint.lo > 0 or joint.hi < 0:
        return "interference"
    A0, Br = mass3*solar*(1-e), mass3*e/r.sqrt()
    allowed = mm
    for z in (d1,d2):
        xi = intersection(product(left,z)[0]/norm_scalar,I(-1,1))
        if xi is None:
            return "nonphysical"
        # (reference mass)^2/r, derived before forming the product r*m.
        dms_out = A0.square()+Br.square()+2*A0*Br*xi
        restrict = intersection(dms_out,DMS_EQUIVALENT)
        if restrict is None:
            return "dependent_solar_mass"
        m2 = r*restrict
        allowed = intersection(allowed,I(max(0,m2.lo),m2.hi).sqrt())
        if allowed is None:
            return "common_mass"
    return None


def controls():
    source = CHECK["load"](331,"output-phase-bands.json")[1]["independent_scalar_window_crossings"]
    both = [h for h in source if h["scalar_IC23"] and h["scalar_IC24"]]
    dms = [h["ratio"]*h["scale_eV2"] for h in both]
    assert max(dms) < DMS.lo
    tests = []
    for h in (both[0],both[len(both)//2],both[-1],max(both,key=lambda a:a["ratio"]*a["scale_eV2"])):
        box = tuple((dec(str(x)).lo,dec(str(x)).hi) for x in
                    (h["ratio"],h["atmospheric_sin2"],h["reactor_sin2"],h["phase"]))
        stop = prune(box)
        assert stop in ("dependent_scale","dependent_solar_mass","common_mass")
        tests.append({"phase":h["phase"],"ratio":h["ratio"],"DMS":h["ratio"]*h["scale_eV2"],"test":stop})
    return {"replayed_331_both_atmospheric":len(both),"highest_DMS_eV2":max(dms),"point_prunes":tests}


def main():
    attempts = controls()
    splits = np.linspace(*BAND, 9)
    todo = deque((B["DOMAIN"]+((lo,hi),),0) for lo,hi in zip(splits[:-1],splits[1:]))
    stats = Counter()
    maximum_depth = 0
    cycle = (1,0,1,2,1,3)
    while todo and stats["visited"] < 180000:
        box,depth = todo.popleft()
        stats["visited"] += 1
        maximum_depth = max(maximum_depth,depth)
        stop = prune(box)
        if stop:
            stats[stop] += 1
            continue
        axis = cycle[depth%len(cycle)]
        lo,hi = box[axis]
        mid = (lo+hi)/2
        todo.extend((box[:axis]+(iv,)+box[axis+1:],depth+1) for iv in ((lo,mid),(mid,hi)))
    queue = list(todo)
    path = HERE / "output-dependent.json"
    path.write_text(json.dumps({"controls":attempts,"counts":dict(stats),"certified":not queue,
                    "maximum_depth":maximum_depth,"unresolved_count":len(queue),"unresolved_examples":queue[:10]},
                    indent=2)+"\n",encoding="utf-8")
    if queue:
        with gzip.open(HERE / "remaining-dependent-queue.json.gz","wt",encoding="utf-8") as file:
            json.dump(queue,file,separators=(",",":"))
    print(path)


if __name__ == "__main__":
    main()
