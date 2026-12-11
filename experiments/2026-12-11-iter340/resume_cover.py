"""Resume the exact 331 frontier with common normalization factored out."""
from collections import Counter, deque
import gzip
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter331" / "same_sign_bands.py"))
B, trig = PREVIOUS["B"], PREVIOUS["trig"]
I, dec, product, mass3 = (B[name] for name in ("I","dec","product","mass3"))
REQUIRED = B["MASS_REQUIRED"]


def load(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def squared(value):
    return value.square()


def interference(box, scope):
    r,a,e = (I(*interval) for interval in box[:3])
    cs,sn = trig(*box[-1])
    PREVIOUS["use_trig"]((cs,sn))
    solar = B["solar_bounds"](a.lo,a.hi,e.lo,e.hi)
    if solar is None:
        return {}, "solar"
    z1, z2 = B["spectral"](r,a,e,0), B["spectral"](r,a,e,1)
    if z1 is None or z2 is None:
        return {}, "nonphysical"
    t3 = (1-a)*(1-e)
    t2 = I(5)/6-t3
    S = (I(5)/6)*r+(1-r)*t3
    c, k = 1+r-S, (I(5)/36)*r
    l3_1 = 4/(c+(c.square()-8*k).sqrt())
    l3_2 = 2/S
    normalize_1, normalize_2 = l3_1.square()*l3_1, l3_2.square()*l3_2
    norm_scalar = (1-r).square()*r.sqrt()*t2.square()*t3
    d1 = tuple(v/normalize_1 for v in z1)
    d2 = tuple(v/normalize_2 for v in z2)
    pref = solar.sqrt()*(1-a).sqrt()*e.sqrt()
    vt2 = (-(1-solar).sqrt()*a.sqrt()-pref*cs, -pref*sn)
    electron = product((cs,sn),(vt2[0],-vt2[1]))
    left = product(electron,electron)
    common_a, common_b = mass3*r.sqrt()*solar*(1-e), mass3*e
    stats = {}
    for sign in scope:
        # Compare numerators using a common positive denominator, before
        # separately normalizing the two phases for the absolute-mass test.
        joint = product(left, (d1[0]-d2[0], sign*(d1[1]-d2[1])))[0]
        result = []
        for dre, dim in (d1,d2):
            cos = product(left,(dre,sign*dim))[0]/norm_scalar
            lower, upper = max(-1,cos.lo), min(1,cos.hi)
            if lower > upper:
                result.append(None)
                continue
            m2 = common_a.square()+common_b.square()+2*common_a*common_b*I(lower,upper)
            result.append(I(max(0,m2.lo),m2.hi).sqrt())
        stats[sign] = joint,result
    return stats, None


def prune(box, scope):
    info, cause = interference(box, scope)
    if cause:
        return set(), cause
    left, direct = set(), False
    for s,(gap,masses) in info.items():
        if gap.lo > 0 or gap.hi < 0:
            direct = True
            continue
        m,n = masses
        if not m or not n or max(m.lo,n.lo,REQUIRED.lo)>min(m.hi,n.hi,REQUIRED.hi):
            continue
        left.add(s)
    return left, "normalized_interference" if direct else "mass"


def check_old():
    cases = load(314, "output-intrinsic-pairs.json")
    checked = 0
    for parent in cases["reactor_groups"]:
        for pair in parent["pairs"]:
            s,t = pair["intrinsic_signs"]
            if s != t:
                continue
            for hit in pair["crossings"][::25]:
                values = (hit["r"],hit["atmospheric_sin2"],parent["reactor_sin2"],255.0)
                box = tuple((dec(str(v)).lo, dec(str(v)).hi) for v in values)
                info, cause = interference(box, [s])
                assert cause is None
                gap, result = info[s]
                assert gap.lo-1e-10 <= 0 <= gap.hi+1e-10
                assert all(m.lo-1e-10 <= hit["original_mass_meV"] <= m.hi+1e-10 for m in result)
                checked += 2
    return checked


def main():
    validated = check_old()
    original = load(331, "output-phase-bands.json")[0]["interval"]["unresolved_boxes"]
    todo = deque(sorted(((tuple(tuple(x) for x in box),depth,set(flags)) for box,depth,flags in original),
                        key=lambda r:r[1]))
    counts = Counter()
    axis_cycle = (1,0,1,2,1,3)
    max_depth = max(d for _,d,_ in todo)
    while todo and counts["visited"] < 180000:
        box, depth, scope = todo.popleft()
        max_depth = max(max_depth,depth)
        counts["visited"] += 1
        remainder, why = prune(box,scope)
        if not remainder:
            counts[why] += 1
            continue
        axis = axis_cycle[depth % len(axis_cycle)]
        lo, hi = box[axis]
        mid = (lo+hi)/2
        todo.extend((box[:axis]+(interval,)+box[axis+1:],depth+1,remainder)
                    for interval in ((lo,mid),(mid,hi)))
    queue = [[box,depth,sorted(flags)] for box,depth,flags in todo]
    path = HERE / "output-resumed.json"
    path.write_text(json.dumps({"resumed_boxes": len(original), "independent_mass_controls": validated,
                                "counts": dict(counts), "max_depth": max_depth, "certified": not queue,
                                "unresolved_boxes": len(queue), "unresolved_examples": queue[:10]},
                               indent=2)+"\n", encoding="utf-8")
    if queue:
        with gzip.open(HERE / "remaining-queue.json.gz","wt",encoding="utf-8") as file:
            json.dump(queue,file,separators=(",",":"))
    print(path)


if __name__ == "__main__":
    main()
