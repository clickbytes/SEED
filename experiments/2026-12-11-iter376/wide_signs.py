"""Outward reduced phase covers for the two remaining negative-102 sign pairs."""
from collections import Counter, deque
import gzip
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter331" / "same_sign_bands.py"))
B, trig, GRID = (PREVIOUS[k] for k in ("B","trig","GRID"))
I, dec, product, mass3 = (B[k] for k in ("I","dec","product","mass3"))
RANGE = B["MASS_REQUIRED"]
ATMS = I(*B["DOMAIN"][1])
PHASE = dec("256.25").lo, dec("257.5").hi


def intersection(*args):
    lo, hi = max(x.lo for x in args), min(x.hi for x in args)
    return I(lo,hi) if lo <= hi else None


def forward(box, pair, flags):
    r,t,e = (I(*interval) for interval in box[:3])
    a = intersection(1-t/(1-e),ATMS)
    if a is None:
        return "tau_geometry", 0, None
    z1, z2 = B["spectral"](r,1-t,I(0),0), B["spectral"](r,1-t,I(0),1)
    if z1 is None or z2 is None:
        return "intrinsic", 0, None
    z1,z2 = (z1[0],pair[0]*z1[1]),(z2[0],pair[1]*z2[1])
    if pair[1] < 0 and flags & 1:
        x,y = product(z1,(z2[0],-z2[1]))
        if y.lo > 0 or y.hi < 0 or x.hi < 0:
            flags &= ~1
    if pair[1] < 0 and not flags:
        return "tau_direction", 0, None
    cs,sn = trig(*box[3])
    PREVIOUS["use_trig"]((cs,sn))
    solar = B["solar_bounds"](a.lo,a.hi,e.lo,e.hi)
    if solar is None:
        return "solar_angle", 0, None
    pref = solar.sqrt()*(1-a).sqrt()*e.sqrt()
    vt2 = (-(1-solar).sqrt()*a.sqrt()-pref*cs,-pref*sn)
    electron = product((cs,sn),(vt2[0],-vt2[1]))
    left = product(electron,electron)
    w1,w2 = (product(left,z) for z in (z1,z2))
    if pair[1] < 0 and flags & 2:
        x,y = product(w1,w2)
        if ((w1[1].lo>0 and w2[1].lo>0) or (w1[1].hi<0 and w2[1].hi<0)
                or y.lo>0 or y.hi<0 or x.hi<0):
            flags &= ~2
    if pair[1] < 0 and not flags:
        return "electron_direction", 0, None
    t2, S = I(5)/6-t, (I(5)/6)*r+(1-r)*t
    c,k = 1+r-S, (I(5)/36)*r
    l3s = (4/(c+(c.square()-8*k).sqrt()),2/S)
    common = (1-r).square()*r.sqrt()*t2.square()*t
    A, Bb = mass3*solar*(1-e)*r.sqrt(), mass3*e
    masses = []
    for w,l3 in zip((w1,w2),l3s):
        xi = intersection(w[0]/(common*l3.square()*l3),I(-1,1))
        if xi is None:
            return "intrinsic", 0, None
        square = A.square()+Bb.square()+2*A*Bb*xi
        masses.append(I(max(0,square.lo),square.hi).sqrt())
    if pair[1] < 0:
        if intersection(RANGE,*masses) is None:
            return "scalar_mass", 0, (masses[0].lo,masses[0].hi,masses[1].lo,masses[1].hi)
    else:
        difference = masses[1]-masses[0]
        if difference.lo > 0:
            return "higher_120", 0, difference.lo
        if difference.hi < 0:
            return "higher_102", 0, -difference.hi
    return None, flags, (masses[0].lo,masses[0].hi,masses[1].lo,masses[1].hi)


def certify(pair):
    reactor = I(*B["DOMAIN"][2])
    t = (1-ATMS)*(1-reactor)
    phases = np.linspace(*PHASE,9)
    queue = deque(((B["DOMAIN"][0],(t.lo,t.hi),B["DOMAIN"][2],(lo,hi)),0,3)
                  for lo,hi in zip(phases[:-1],phases[1:]))
    orders = (1,0,1,2,1,3)
    counts = Counter()
    min_ordering_gap = math.inf
    while queue and counts["visited"] < 140000:
        box,depth,flags = queue.popleft()
        counts["visited"] += 1
        cut,remainder,bound = forward(box,pair,flags)
        if cut:
            counts[cut] += 1
            if cut.startswith("higher"):
                min_ordering_gap = min(min_ordering_gap,bound)
            continue
        axis = orders[depth%len(orders)]
        lo,hi = box[axis]
        mid = (lo+hi)/2
        queue.extend((box[:axis]+(iv,)+box[axis+1:],depth+1,remainder)
                     for iv in ((lo,mid),(mid,hi)))
    output = {"pair":pair,"counts":dict(counts),"certified":not queue,"unresolved":len(queue),
              "certified_ordering_gap_meV":min_ordering_gap if not queue and math.isfinite(min_ordering_gap) else None,
              "unresolved_examples":list(queue)[:10]}
    return output,list(queue)


def controls():
    m = GRID["masses"]
    roots, order = Counter(),0
    for p in (256.25, 256.875, 257.5):
        m.__globals__["CP"] = np.exp(1j*np.deg2rad(p))
        for r in (.029,.0299,.0308):
            for e in (.02135,.0222):
                aa = np.linspace(.438,.502,65)
                one,two = m(r,aa,e,0),m(r,aa,e,1)
                finite = np.isfinite(one[-1][0]) & np.isfinite(two[1][0])
                vals = (two[1][0]-one[-1][0])[finite]
                assert np.all(vals > 0)
                order += len(vals)
                dif = one[-1][0]-two[-1][0]
                for idx in np.flatnonzero(dif[:-1]*dif[1:] < 0):
                    a = brentq(lambda x:m(r,x,e,0)[-1][0][0]-m(r,x,e,1)[-1][0][0],aa[idx],aa[idx+1])
                    def bounds(x):
                        ix = dec(str(x))
                        return ix.lo,ix.hi
                    t = (1-I(a-1e-10,a+1e-10))*(1-dec(str(e)))
                    result = forward((bounds(r),(t.lo,t.hi),bounds(e),bounds(p)),(-1,-1),3)
                    assert result[0] in ("scalar_mass",None), (p,r,e,a,result)
                    roots[str(result[0])] += 1
    return {"same_sign_root_controls":dict(roots),"direct_order_controls":order}


if __name__ == "__main__":
    checked = controls()
    rows = []
    for pair in ((-1,-1),(-1,1)):
        result,queue = certify(pair)
        rows.append(result)
        if queue:
            with gzip.open(HERE/f"remaining-{pair[0]}-{pair[1]}.json.gz","wt",encoding="utf-8") as file:
                json.dump(queue,file,separators=(",",":"))
    path = HERE / "output-wide-signs.json"
    path.write_text(json.dumps({"controls":checked,"tests":rows},indent=2)+"\n",encoding="utf-8")
    print(path)
