"""Outward enclosure across finite tolerances, preserving E17."""
import contextlib
import io
import json
import math
import runpy
from itertools import product as combinations
from pathlib import Path

with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                               "2026-12-11-iter252/enclose.py"))
I, dec, down, up = (prior[k] for k in ("I", "dec", "down", "up"))
product, mass3 = prior["product"], prior["mass3"]
cos0, sin0 = prior["raw_cos"], prior["raw_sin"]
pi = dec("3.1415926535897932384626433832795")


def fraction_box(center, width, fraction, side):
    a = dec(center) + side*dec(width)*fraction
    c = dec(center)
    return I(min(a.lo, c.lo), max(a.hi, c.hi))


def phase_trig(shift_deg):
    shift = shift_deg*pi/180
    limit = max(abs(shift.lo), abs(shift.hi))
    error = (I(limit).square()*I(limit)/6).hi
    sin = shift+I(-error, error)
    cos = I((1-I(limit).square()/2).lo, 1.)
    return cos0*cos-sin0*sin, sin0*cos+cos0*sin


def e17(s, atm, reactor, cs):
    return s*atm+(1-s)*(1-atm)*reactor-2*(s*(1-s)*atm*(1-atm)*reactor).sqrt()*cs


def solar_range(atm, reactor, cs, fraction):
    center = dec("0.31332764764391396")
    spread = dec("0.0001")*fraction
    lo, hi = (center-spread).lo, (center+spread).hi
    target = I(1)/6
    # dT1/dsolar > atm-(1-atm)*s13 because cos(delta)<0 and solar<1/2.
    assert 0 < lo < hi < .5 and cs.hi < 0 and (atm-(1-atm)*reactor).lo > 0
    if e17(I(hi), atm, reactor, cs).hi < target.lo or e17(I(lo), atm, reactor, cs).lo > target.hi:
        return None
    a, b = lo, hi
    for _ in range(25):
        middle = (a+b)/2
        if e17(I(middle), atm, reactor, cs).hi < target.lo:
            a = middle
        else:
            b = middle
    lo = a
    a, b = lo, hi
    for _ in range(25):
        middle = (a+b)/2
        if e17(I(middle), atm, reactor, cs).lo > target.hi:
            b = middle
        else:
            a = middle
    return I(lo, b)


def interval_mass(r, alpha_sign, tau3, left, A0, B):
    l3 = 2/((I(5)/6)*r+(1-r)*tau3)
    eps = l3*r.sqrt()/6
    real_x = ((1+r)*l3-4-25*eps.square())/8
    imag_x = alpha_sign*(eps.square()-real_x.square()).sqrt()
    Gre, Gim = 4+4*real_x, -4*imag_x
    phase = product(left, product((l3-Gre, Gim), (Gre-r*l3, Gim)))
    cs_rel = phase[0]/(phase[0].square()+phase[1].square()).sqrt()
    A = A0*r.sqrt()
    return (A.square()+B.square()+2*A*B*cs_rel).sqrt()


def run(frac, n=1024):
    bands = {1: [math.inf, -math.inf], -1: [math.inf, -math.inf]}
    visited = 0
    for atm_side, reactor_side, delta_side in combinations((-1, 1), repeat=3):
        atm = fraction_box("0.447", "0.0001", frac, atm_side)
        reactor = fraction_box("0.02270457184752106", "0.00001", frac, reactor_side)
        shift = fraction_box("0", "0.1", frac, delta_side)
        cs, sn = phase_trig(shift)
        solar = solar_range(atm, reactor, cs, frac)
        if solar is None:
            continue
        visited += 1
        tau3 = (1-atm)*(1-reactor)
        pref = solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()
        vt2 = (-(1-solar).sqrt()*atm.sqrt()-pref*cs, -pref*sn)
        e2 = product((cs, sn), (vt2[0], -vt2[1]))
        left = product(e2, e2)
        A0, B = mass3*solar*(1-reactor), mass3*reactor
        for k in range(n):
            r = I((I(290*n+18*k)/(10000*n)).lo, (I(290*n+18*(k+1))/(10000*n)).hi)
            for sign in (-1, 1):
                result = interval_mass(r, sign, tau3, left, A0, B)
                bands[sign] = [min(result.lo, bands[sign][0]), max(result.hi, bands[sign][1])]
    separated = bands[1][1] < dec("2.999").lo and bands[-1][0] > dec("3.001").hi
    return {"fraction": frac, "angular_subboxes": visited, "ratio_cells_per_subbox": n,
            "equal_sign_meV": bands[1], "opposite_sign_meV": bands[-1], "both_separated": separated}


print(json.dumps({"enclosures": [run(frac) for frac in (1/32, 1/16, 1/8, 1/4)]}, indent=2))
