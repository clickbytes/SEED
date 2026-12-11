"""Outward cover for equal-sign mass crossings at fixed 255 degrees."""
from collections import Counter
import contextlib
from functools import lru_cache
import io
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
with contextlib.redirect_stdout(io.StringIO()):
    SRC = runpy.run_path(str(ROOT / "2026-12-11-iter252" / "enclose.py"))
I, dec, product, mass3 = (SRC[key] for key in ("I", "dec", "product", "mass3"))
CS, SN = SRC["raw_cos"], -SRC["raw_sin"]
SCALAR = I(dec(".002450").lo, dec(".002592").hi)
MASS_REQUIRED = 3*(dec(".002514")/SCALAR).sqrt()
TARGET = I(1)/6
DOMAIN = tuple((dec(lo).lo, dec(hi).hi) for lo, hi in
               ((".029", ".0308"), (".438", ".502"), (".02135", ".0222")))
SOLAR = (dec(".2954").lo, dec(".3222").hi)


@lru_cache(maxsize=131072)
def solar_bounds(atm_lo, atm_hi, e_lo, e_hi):
    a, e = I(atm_lo, atm_hi), I(e_lo, e_hi)
    b = (1-a)*e
    c = (a*b).sqrt()*(-2*CS)

    def tau(s):
        x = I(s)
        return x*a+(1-x)*b+(x*(1-x)).sqrt()*c

    lower, upper = SOLAR
    if tau(upper).hi < TARGET.lo or tau(lower).lo > TARGET.hi:
        return None
    # E17 is strictly increasing with s in this domain. Determine safe
    # scalar endpoints even when atmospheric/reactor are intervals.
    lo, hi = lower, upper
    for _ in range(20):
        mid = (lo+hi)/2
        if tau(mid).hi < TARGET.lo:
            lo = mid
        else:
            hi = mid
    lower = lo
    lo, hi = lower, upper
    for _ in range(20):
        mid = (lo+hi)/2
        if tau(mid).lo > TARGET.hi:
            hi = mid
        else:
            lo = mid
    return I(lower, hi)


def spectral(r, atm, reactor, align):
    tau3 = (1-atm)*(1-reactor)
    S = (I(5)/6)*r+(1-r)*tau3
    if align == 0:
        c, k = 1+r-S, (I(5)/36)*r
        disc = (c.square()-8*k).sqrt()
        high = (c+disc)/(2*k)
        high_eps = high*r.sqrt()/6
        high_cos = ((1+r)*high-4-25*high_eps.square())/(8*high_eps)
        assert high_cos.hi < -1
        l3 = 4/(c+disc)
    else:
        l3 = 2/S
    l2 = r*l3
    eps = l3*r.sqrt()/6
    x = ((1+r)*l3-4-25*eps.square())/8
    y_sq = eps.square()-x.square()
    if y_sq.hi < 0:
        return None
    y = I(max(y_sq.lo, 0), y_sq.hi).sqrt()
    if align == 0:
        # G=(HM)_tau,tau=4+16w+4w*+40|w|²+16w²+100|w|²w.
        re_g = 4+20*x+40*eps.square()+16*(x.square()-y.square())+100*eps.square()*x
        im_g = (12+32*x+100*eps.square())*y
        m_re, m_im = 1+4*x, 4*y
        return product((l3*m_re-re_g, im_g-l3*m_im), (re_g-l2*m_re, im_g-l2*m_im))
    re_g, im_g = 4+4*x, -4*y
    return product((l3-re_g, im_g), (re_g-l2, im_g))


def mass(r, s, atm, reactor, arg):
    pref = s.sqrt()*(1-atm).sqrt()*reactor.sqrt()
    vt2 = (-(1-s).sqrt()*atm.sqrt()-pref*CS, -pref*SN)
    electron = product((CS, SN), (vt2[0], -vt2[1]))
    phase = product(product(electron, electron), arg)
    magnitude_sq = phase[0].square()+phase[1].square()
    magnitude = I(max(0., magnitude_sq.lo), magnitude_sq.hi).sqrt()
    cosine = phase[0]/magnitude if magnitude.lo > 0 else I(-1, 1)
    cosine = I(max(-1., cosine.lo), min(1., cosine.hi))
    A, B = mass3*r.sqrt()*s*(1-reactor), mass3*reactor
    m2 = A.square()+B.square()+2*A*B*cosine
    return I(max(0, m2.lo), m2.hi).sqrt()


def prune(box, signs_left):
    r,a,e = (I(lo, hi) for lo, hi in box)
    s = solar_bounds(a.lo, a.hi, e.lo, e.hi)
    if s is None:
        return set(), "solar"
    first, second = spectral(r,a,e,0), spectral(r,a,e,1)
    if first is None or second is None:
        return set(), "nonphysical"
    remains = set()
    for sign in signs_left:
        m = mass(r,s,a,e,(first[0], sign*first[1]))
        if m.hi < MASS_REQUIRED.lo or m.lo > MASS_REQUIRED.hi:
            continue
        n = mass(r,s,a,e,(second[0], sign*second[1]))
        if max(m.lo,n.lo,MASS_REQUIRED.lo) <= min(m.hi,n.hi,MASS_REQUIRED.hi):
            remains.add(sign)
    return remains, "mass"


def certify():
    pending = [(DOMAIN, 0, {-1,1})]
    counts = Counter()
    max_depth = 0
    while pending and counts["visited"] < 200000:
        box, depth, scope = pending.pop()
        counts["visited"] += 1
        max_depth = max(max_depth, depth)
        signs_left, reason = prune(box, scope)
        if not signs_left:
            counts[reason] += 1
            continue
        # Atmospheric coordinate has the widest and most sensitive range.
        # Double its turns relative to ratio and reactor coordinates.
        axis = (1, 0, 1, 2)[depth % 4]
        lo, hi = box[axis]
        mid = (lo+hi)/2
        for replacement in ((lo, mid), (mid, hi)):
            pending.append((box[:axis]+(replacement,)+box[axis+1:], depth+1, signs_left))
    return {"visited": counts["visited"], "pruned": dict(counts), "max_depth": max_depth,
            "unresolved_boxes": len(pending), "certified": not pending,
            "unresolved_examples": [[box, depth, sorted(signs)] for box, depth, signs in pending[:20]]}


def controls():
    d = json.loads((ROOT / "2026-12-11-iter314" / "output-intrinsic-pairs.json").read_text(encoding="utf-8-sig"))
    hits = 0
    for row in d["reactor_groups"]:
        for pair in row["pairs"]:
            signs = pair["intrinsic_signs"]
            if signs[0] != signs[1] or not pair["crossings"]:
                continue
            for hit in pair["crossings"][::25]:
                r, ath, e, s = (dec(str(val)) for val in (hit["r"], hit["atmospheric_sin2"],
                               row["reactor_sin2"], hit["solar_sin2"]))
                for a in (0,1):
                    arg = spectral(r,ath,e,a)
                    m = mass(r,s,ath,e,(arg[0], signs[a]*arg[1]))
                    assert m.lo-1e-10 <= hit["original_mass_meV"] <= m.hi+1e-10
                    assert m.lo > MASS_REQUIRED.hi or m.hi < MASS_REQUIRED.lo
                    hits += 1
    return hits


if __name__ == "__main__":
    checked = controls()
    result = certify()
    path = HERE / "output-certificate.json"
    path.write_text(json.dumps({"mass_band_at_reference_meV": [MASS_REQUIRED.lo,MASS_REQUIRED.hi],
                   "checked_archived_314_masses": checked, **result}, indent=2)+"\n", encoding="utf-8")
    print(path)
