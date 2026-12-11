"""Reduced two-variable phase criterion and denser kinematic witness scan."""
from collections import Counter, deque
import gzip
import json
import math
from itertools import product as combinations
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OLD = runpy.run_path(str(ROOT / "2026-12-11-iter348" / "dependent_splittings.py"))
B, trig = OLD["B"], OLD["trig"]
I, dec, complex_product, mass3 = (OLD[key] for key in ("I","dec","product","mass3"))
GRID = OLD["CHECK"]["PREVIOUS"]["GRID"]
PHASE = OLD["BAND"]
CS, SN = trig(*PHASE)
REACTOR = I(*B["DOMAIN"][2])


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def projection():
    path = ROOT / "2026-12-11-iter348" / "remaining-dependent-queue.json.gz"
    with gzip.open(path,"rt",encoding="utf-8") as f:
        rows = json.load(f)
    return len(rows), [min(row[0][1][0] for row in rows),max(row[0][1][1] for row in rows)]


def cut(box, atms, enabled):
    r,t = (I(*interval) for interval in box)
    a = OLD["intersection"](1-t/(1-REACTOR),atms)
    if a is None:
        return [], "geometry"
    z1, z2 = B["spectral"](r,1-t,I(0),0), B["spectral"](r,1-t,I(0),1)
    if z1 is None or z2 is None:
        return [], "intrinsic"
    remain = set(enabled)
    if "equal_direction" in remain:
        x,y = complex_product(z1, (z2[0],-z2[1]))
        if y.lo > 0 or y.hi < 0 or x.hi < 0:
            remain.remove("equal_direction")
    if not remain:
        return [], "tau_direction"
    solar = B["solar_bounds"](a.lo,a.hi,REACTOR.lo,REACTOR.hi)
    if solar is None:
        return [], "solar_angle"
    vt2 = (-(1-solar).sqrt()*a.sqrt()-solar.sqrt()*(1-a).sqrt()*REACTOR.sqrt()*CS,
          -solar.sqrt()*(1-a).sqrt()*REACTOR.sqrt()*SN)
    electron = complex_product((CS,SN),(vt2[0],-vt2[1]))
    left = complex_product(electron,electron)
    w1,w2 = (complex_product(left,z) for z in (z1,z2))
    if "conjugate_direction" in remain:
        x,y = complex_product(w1,w2)
        if ((w1[1].lo > 0 and w2[1].lo > 0) or (w1[1].hi < 0 and w2[1].hi < 0)
                or y.lo > 0 or y.hi < 0 or x.hi < 0):
            remain.remove("conjugate_direction")
    if not remain:
        return [], "electron_direction"
    scales = OLD["intersection"](OLD["DMA"],OLD["DMS"]/r)
    if scales is None:
        return [], "scale"
    mm = 3*(OLD["REFERENCE"]/scales).sqrt()
    t2, S = I(5)/6-t, (I(5)/6)*r+(1-r)*t
    c,k = 1+r-S, (I(5)/36)*r
    l3s = (4/(c+(c.square()-8*k).sqrt()),2/S)
    common = (1-r).square()*r.sqrt()*t2.square()*t
    A0, Br = mass3*solar*(1-REACTOR), mass3*REACTOR/r.sqrt()
    allowed = mm
    for w,l3 in zip((w1,w2),l3s):
        xi = OLD["intersection"](w[0]/(common*l3.square()*l3),I(-1,1))
        if xi is None:
            return [], "intrinsic"
        m2_div_r = A0.square()+Br.square()+2*A0*Br*xi
        inside = OLD["intersection"](m2_div_r,OLD["DMS_EQUIVALENT"])
        if inside is None:
            return [], "solar_splitting"
        m2 = r*inside
        allowed = OLD["intersection"](allowed,I(max(0,m2.lo),m2.hi).sqrt())
        if allowed is None:
            return [], "mass"
    return sorted(remain), None


def covers(atms):
    t3 = (1-atms)*(1-REACTOR)
    todo = deque([((B["DOMAIN"][0],(t3.lo,t3.hi)),0,["equal_direction","conjugate_direction"])])
    OLD["CHECK"]["PREVIOUS"]["use_trig"]((CS,SN))
    stats = Counter()
    while todo and stats["visited"] < 150000:
        box,depth,enabled = todo.popleft()
        stats["visited"] += 1
        remains, why = cut(box,atms,enabled)
        if not remains:
            stats[why] += 1
            continue
        axis = (1,1,0,1,0)[depth%5]
        lo,hi = box[axis]
        mid = (lo+hi)/2
        todo.extend((box[:axis]+(iv,)+box[axis+1:],depth+1,remains) for iv in ((lo,mid),(mid,hi)))
    queue = list(todo)
    return {"tau_probability_domain":[t3.lo,t3.hi],"counts":dict(stats),"certified":not queue,
            "remaining_by_criterion": dict(Counter(key for _,_,keys in queue for key in keys)),
            "remaining_examples":queue[:10]}, queue


def sampled():
    rgrid, egrid, pgrid = (np.linspace(lo,hi,9) for lo,hi in ((.029,.0308),(.02135,.0222),(256.25,257.5)))
    atms = np.linspace(*GRID["LIMITS"][:, 1], 257)
    count = 0
    best = None
    mass = GRID["masses"]
    for r,e,p in combinations(rgrid,egrid,pgrid):
        mass.__globals__["CP"] = np.exp(1j*np.deg2rad(p))
        def diff(a):
            return mass(r,a,e,0)[1][0]-mass(r,a,e,1)[1][0]
        sampled_diff = diff(atms)
        for i in np.flatnonzero(sampled_diff[:-1]*sampled_diff[1:] < 0):
            a = brentq(lambda value:diff(value)[0],atms[i],atms[i+1],xtol=1e-14)
            m = mass(r,a,e,0)[1][0][0]
            scale = .002514*(3/m)**2
            if not .002454 <= scale <= .002576:
                continue
            count += 1
            dms = r*scale
            if best is None or dms > best["DMS_eV2"]:
                best = {"DMS_eV2":dms,"DMA_eV2":scale,"r":r,"atmospheric_sin2":a,
                        "solar_sin2":float(GRID["solar"](a,e)),"reactor_sin2":e,"delta_deg":p}
    assert best is not None
    verify = GRID["PREVIOUS"]["masses"]
    verify.__globals__.update(atm=best["atmospheric_sin2"],reactor=best["reactor_sin2"])
    m = [verify(best["r"],best["delta_deg"],a)[1]*np.sqrt(best["DMA_eV2"]/.002514) for a in (0,1)]
    assert max(abs(v-3) for v in m) < 1e-9
    return {"roots_inside_both_DMA_intervals":count,"best_sampled":best,"independently_replayed_masses_meV":m}


if __name__ == "__main__":
    original_count, atms = projection()
    result,queue = covers(I(*atms))
    attained = sampled()
    dest = HERE / "output-reduced.json"
    dest.write_text(json.dumps({"input_queue_count":original_count,"outward_atmospheric_projection":atms,
                    "continuous":result,"screen":attained},indent=2)+"\n",encoding="utf-8")
    if queue:
        with gzip.open(HERE / "remaining-phase-queue.json.gz","wt",encoding="utf-8") as f:
            json.dump(queue,f,separators=(",",":"))
    print(dest)
