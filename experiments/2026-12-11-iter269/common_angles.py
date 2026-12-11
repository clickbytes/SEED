"""Extend the directed kinematic comparison to common angular boxes."""
import contextlib
from itertools import product as combinations
import io
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(ROOT / "2026-12-11-iter253/angle_box.py"))
I, dec = engine["I"], engine["dec"]
phase_trig, product = engine["phase_trig"], engine["product"]
solar_range, interval120 = engine["solar_range"], engine["interval_mass"]
mass3, fraction_box = engine["mass3"], engine["fraction_box"]
dot, tau = [[2, -2], [-2, 5]], [-1, 2]
triples = list(combinations((0, 1), repeat=3))


def roots(r, tau3):
    S = (I(5)/6)*r+(1-r)*tau3
    c, k = 1+r-S, (I(5)/36)*r
    disc = (c.square()-8*k).sqrt()
    return 4/(c+disc), (c+disc)/(2*k)


def interval102(r, sign, tau3, left, A0, B):
    l3, high = roots(r, tau3)
    l2 = r*l3
    eps = l3*r.sqrt()/6
    high_eps = high*r.sqrt()/6
    high_cos = ((1+r)*high-4-25*high_eps.square())/(8*high_eps)
    assert high_cos.hi < -1
    re = ((1+r)*l3-4-25*eps.square())/8
    im = sign*(eps.square()-re.square()).sqrt()
    coeff = ((I(1), I(0)), (re, im))
    gre, gim = I(0), I(0)
    for i, j, k in triples:
        u, v = product(product(coeff[i], (coeff[j][0], -coeff[j][1])), coeff[k])
        multiplier = tau[i]*dot[i][j]*dot[j][k]*tau[k]
        gre, gim = gre+multiplier*u, gim+multiplier*v
    mre, mim = 1+4*re, 4*im
    relative = product(left, product((l3*mre-gre, gim-l3*mim), (gre-l2*mre, gim-l2*mim)))
    cs_rel = relative[0]/(relative[0].square()+relative[1].square()).sqrt()
    A = A0*r.sqrt()
    return (A.square()+B.square()+2*A*B*cs_rel).sqrt(), high_cos.hi


def evaluate(r, solar, atm, reactor, cs, sn):
    tau3 = (1-atm)*(1-reactor)
    pref = solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()
    vt2 = (-(1-solar).sqrt()*atm.sqrt()-pref*cs, -pref*sn)
    e2 = product((cs, sn), (vt2[0], -vt2[1]))
    left = product(e2, e2)
    A0, B = mass3*solar*(1-reactor), mass3*reactor
    first, high_cos = {}, -math.inf
    for sign in (-1, 1):
        first[sign], cosine = interval102(r, sign, tau3, left, A0, B)
        high_cos = max(cosine, high_cos)
    second = {sign: interval120(r, sign, tau3, left, A0, B) for sign in (-1, 1)}
    return {f"{a},{b}": first[a]-second[b] for a, b in combinations((1, -1), repeat=2)}, high_cos


def profile(frac, cells=1024):
    out = {f"{a},{b}": [math.inf, -math.inf] for a, b in combinations((1, -1), repeat=2)}
    valid_boxes, high_cos = 0, -math.inf
    for atm_side, reactor_side, delta_side in combinations((-1, 1), repeat=3):
        atm = fraction_box("0.447", "0.0001", frac, atm_side)
        reactor = fraction_box("0.02270457184752106", "0.00001", frac, reactor_side)
        cs, sn = phase_trig(fraction_box("0", "0.1", frac, delta_side))
        solar = solar_range(atm, reactor, cs, frac)
        if solar is None:
            continue
        valid_boxes += 1
        for k in range(cells):
            r = I((I(290*cells+18*k)/(10000*cells)).lo, (I(290*cells+18*(k+1))/(10000*cells)).hi)
            diffs, cos = evaluate(r, solar, atm, reactor, cs, sn)
            high_cos = max(high_cos, cos)
            for key, x in diffs.items():
                out[key] = [min(x.lo, out[key][0]), max(x.hi, out[key][1])]
    separated = all(hi < 0 or lo > 0 for lo, hi in out.values())
    return {"fraction": frac, "angular_subboxes": valid_boxes, "ratio_cells_per_subbox": cells,
            "higher_102_root_cos_upper": high_cos, "branch_differences_meV": out,
            "separated": separated, "gap_lower_meV": min(min(abs(lo), abs(hi)) for lo, hi in out.values()) if separated else None}


def control():
    checks = json.loads((ROOT / "2026-12-11-iter266" / "output-tau-102.txt")
                       .read_text(encoding="utf-8-sig"))["takagi_common_ratio_controls"]
    for i in range(0, len(checks), 2):
        a = {x["alpha_sign_for_raw_positive_delta"]: x for x in checks[i:i+2]}
        r = dec(str(checks[i]["ratio"]))
        row, _ = evaluate(r, dec("0.31332764764391396"), dec("0.447"),
                          dec("0.02270457184752106"), engine["cos0"], engine["sin0"])
        for s, t in combinations((1, -1), repeat=2):
            box = row[f"{s},{t}"]
            difference = a[s]["alignment102"]["mass_meV"]-a[t]["alignment120"]["mass_meV"]
            assert box.lo-1e-12 <= difference <= box.hi+1e-12


control()
print(json.dumps({"takagi_difference_controls": 16,
                  "profiles": [profile(frac) for frac in (.25, .5, 1.)]}, indent=2))
