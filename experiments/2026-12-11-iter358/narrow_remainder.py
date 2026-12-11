"""Reproduce the 340 work-list resume without a solar splitting constraint."""
from collections import Counter, deque
import gzip
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter355" / "reduced_phase.py"))
B, trig = PREVIOUS["B"], PREVIOUS["trig"]
I, dec, product, mass3 = (PREVIOUS[name] for name in ("I","dec","complex_product","mass3"))
prior_use = PREVIOUS["OLD"]["CHECK"]["PREVIOUS"]["use_trig"]
RANGE = B["MASS_REQUIRED"]
intersect = PREVIOUS["OLD"]["intersection"]
RELATIVE_WIDTHS = (.0018,.018,.00085,.20)


def forward(box, limits, flags):
    r,t,e = (I(*interval) for interval in box[:3])
    a = intersect(1-t/(1-e), I(*limits))
    if a is None:
        return "tau_geometry", 0
    z1, z2 = B["spectral"](r,1-t,I(0),0), B["spectral"](r,1-t,I(0),1)
    if z1 is None or z2 is None:
        return "intrinsic", 0
    if flags & 1:
        x,y = product(z1,(z2[0],-z2[1]))
        if y.lo > 0 or y.hi < 0 or x.hi < 0:
            flags &= ~1
    if not flags:
        return "tau_direction", 0
    cs,sn = trig(*box[3])
    prior_use((cs,sn))
    solar = B["solar_bounds"](a.lo,a.hi,e.lo,e.hi)
    if solar is None:
        return "solar_angle", 0
    pref = solar.sqrt()*(1-a).sqrt()*e.sqrt()
    vt2 = (-(1-solar).sqrt()*a.sqrt()-pref*cs,-pref*sn)
    electron = product((cs,sn),(vt2[0],-vt2[1]))
    left = product(electron,electron)
    w1,w2 = (product(left,z) for z in (z1,z2))
    if flags & 2:
        x,y = product(w1,w2)
        if ((w1[1].lo>0 and w2[1].lo>0) or (w1[1].hi<0 and w2[1].hi<0)
                or y.lo>0 or y.hi<0 or x.hi<0):
            flags &= ~2
    if not flags:
        return "electron_direction", 0
    t2, S = I(5)/6-t, (I(5)/6)*r+(1-r)*t
    c,k = 1+r-S, (I(5)/36)*r
    l3s = (4/(c+(c.square()-8*k).sqrt()),2/S)
    common = (1-r).square()*r.sqrt()*t2.square()*t
    m2, m3 = mass3*solar*(1-e)*r.sqrt(), mass3*e
    span = RANGE
    for w,l3 in zip((w1,w2),l3s):
        xi = intersect(w[0]/(common*l3.square()*l3),I(-1,1))
        if xi is None:
            return "intrinsic", 0
        square = m2.square()+m3.square()+2*m2*m3*xi
        span = intersect(span,I(max(0,square.lo),square.hi).sqrt())
        if span is None:
            return "mass", 0
    return None, flags


def convert(source):
    r, a, e, phase = source
    t = (1-I(*a))*(1-I(*e))
    return (tuple(r),(t.lo,t.hi),tuple(e),tuple(phase)), tuple(a)


def controls():
    cases = json.loads((ROOT / "2026-12-11-iter314" / "output-intrinsic-pairs.json").read_text(encoding="utf-8-sig"))
    done = 0
    for row in cases["reactor_groups"]:
        pair = next(x for x in row["pairs"] if x["intrinsic_signs"] == [1,1])
        for h in pair["crossings"][::25]:
            coordinates = h["r"],h["atmospheric_sin2"],row["reactor_sin2"],255.0
            box,atm = convert(tuple((dec(str(v)).lo, dec(str(v)).hi) for v in coordinates))
            why, flags = forward(box,atm,3)
            assert why == "mass" and flags == 0
            done += 1
    return done


if __name__ == "__main__":
    checked = controls()
    source_path = ROOT / "2026-12-11-iter340" / "remaining-queue.json.gz"
    with gzip.open(source_path,"rt",encoding="utf-8") as file:
        original = json.load(file)
    queue = deque()
    for source, _, signs in original:
        assert signs == [1]
        box,atm = convert(source)
        queue.append((box,atm,3,0))
    stats = Counter()
    max_depth = 0
    while queue and stats["visited"] < 280000:
        box,atm,flags,depth = queue.popleft()
        max_depth = max(max_depth,depth)
        stats["visited"] += 1
        halt, remains = forward(box,atm,flags)
        if halt:
            stats[halt] += 1
            continue
        # Compare widths, prioritizing the independent tau probability.
        scales = (1,5,1,.5)
        axis = max(range(4),key=lambda j:(box[j][1]-box[j][0])*scales[j]/RELATIVE_WIDTHS[j])
        lo,hi = box[axis]
        mid = (lo+hi)/2
        queue.extend((box[:axis]+(iv,)+box[axis+1:],atm,remains,depth+1) for iv in ((lo,mid),(mid,hi)))
    output = HERE / "output-narrow-remainder.json"
    residual = list(queue)
    output.write_text(json.dumps({"input_queue":len(original),"controls":checked,"counts":dict(stats),
                      "certified":not residual,"max_additional_depth":max_depth,"remaining":len(residual),
                      "remaining_flags":dict(Counter(flags for _,_,flags,_ in residual)),
                      "remaining_examples":residual[:10]}, indent=2)+"\n", encoding="utf-8")
    if residual:
        with gzip.open(HERE/"remaining-narrow-queue.json.gz","wt",encoding="utf-8") as file:
            json.dump(residual,file,separators=(",",":"))
    print(output)
