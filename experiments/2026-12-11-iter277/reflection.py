"""Verify exact sign conjugation and seek a broad-phase kinematic crossing."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
audit = base["AUDIT"]
atm, reactor = .447, .02270457184752106
m3 = np.sqrt(.002514)*1000


def solar_angle(delta):
    cs = np.cos(np.deg2rad(delta))
    def invariant(s):
        return s*atm+(1-s)*(1-atm)*reactor-2*np.sqrt(s*(1-s)*atm*(1-atm)*reactor)*cs
    lo, hi = .27, .35
    assert invariant(lo) < 1/6 < invariant(hi)
    for _ in range(55):
        m = (lo+hi)/2
        if invariant(m) < 1/6:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def masses(r, delta, align):
    solar = solar_angle(delta)
    t3 = (1-atm)*(1-reactor)
    S = r*5/6+(1-r)*t3
    if align == 0:
        c, k = 1+r-S, 5*r/36
        l3 = 4/(c+np.sqrt(c*c-8*k))
    else:
        l3 = 2/S
    eps = l3*np.sqrt(r)/6
    alpha0 = np.arccos(((1+r)*l3-4-25*eps*eps)/(8*eps))
    a = np.array([0, 1, -1])
    b = np.array([1, 0, 2]) if align == 0 else np.array([1, 2, 0])
    cp = np.exp(1j*np.deg2rad(delta))
    s12, s23, s13 = np.sqrt([solar, atm, reactor])
    c12, c23 = np.sqrt(1-np.array([solar, atm]))
    vt2 = -c12*s23-s12*c23*s13*cp
    ranked = {}
    for sign in (-1, 1):
        M = np.outer(a, a)+eps*np.exp(1j*sign*alpha0)*np.outer(b, b)
        U, spectrum, _ = audit["takagi_by_hermitian_eigensystem"](M)
        np.testing.assert_allclose(spectrum[1:]**2, l3*np.array([r, 1]), atol=1e-12)
        np.testing.assert_allclose(abs(U[2, :])**2, [1/6, 5/6-t3, t3], atol=1e-12)
        z = (s12/s13*cp*U[2, 1]/U[2, 2]*c23/vt2)**2
        mass = abs(m3*np.sqrt(r)*solar*(1-reactor)*z/abs(z)+m3*reactor)
        ranked[sign] = float(mass)
    return ranked


def difference(r, delta, s102, s120):
    return masses(r, delta, 0)[s102]-masses(r, delta, 1)[s120]


reflections = []
for r, delta, align, sign in product((.029, .0299, .0308), (104.9, 105., 105.1), (0, 1), (-1, 1)):
    one = masses(r, delta, align)[sign]
    other = masses(r, 360-delta, align)[-sign]
    assert abs(one-other) < 1e-11
    reflections.append(abs(one-other))

rgrid, dgrid = np.linspace(.029, .0308, 5), np.linspace(250, 260, 41)
pairs = list(product((-1, 1), repeat=2))
observed = {f"{a},{b}": [np.inf, -np.inf] for a, b in pairs}
crossings = []
for r in rgrid:
    last = {}
    for delta in dgrid:
        one, two = masses(r, delta, 0), masses(r, delta, 1)
        for a, b in pairs:
            diff = one[a]-two[b]
            key = f"{a},{b}"
            observed[key] = [min(observed[key][0], diff), max(observed[key][1], diff)]
            if key in last and diff*last[key][1] < 0:
                lo, hi = last[key][0], delta
                flo = last[key][1]
                bracket = [float(lo), float(hi)]
                for _ in range(50):
                    mid = (lo+hi)/2
                    if difference(r, mid, a, b)*flo > 0:
                        lo = mid
                    else:
                        hi = mid
                d = (lo+hi)/2
                mass_102, mass_120 = masses(r, d, 0)[a], masses(r, d, 1)[b]
                assert abs(mass_102-mass_120) < 1e-11
                crossings.append({"r": float(r), "initial_bracket_deg": bracket, "raw_delta_deg": float(d),
                                  "solar": float(solar_angle(d)), "alpha_signs": [a, b],
                                  "mass_102_meV": mass_102, "mass_120_meV": mass_120})
            last[key] = delta, diff
def crossing_at_ratio(r):
    lo, hi = 255.5, 256.
    flo = difference(r, lo, 1, -1)
    assert flo*difference(r, hi, 1, -1) < 0
    for _ in range(45):
        middle = (lo+hi)/2
        if difference(r, middle, 1, -1)*flo > 0:
            lo = middle
        else:
            hi = middle
    d = (lo+hi)/2
    return d, masses(r, d, 0)[1]


lo, hi = .02945, .0299
assert crossing_at_ratio(lo)[1] < 3 < crossing_at_ratio(hi)[1]
for _ in range(45):
    r = (lo+hi)/2
    if crossing_at_ratio(r)[1] < 3:
        lo = r
    else:
        hi = r
r = (lo+hi)/2
delta, m102 = crossing_at_ratio(r)
m120 = masses(r, delta, 1)[-1]
assert max(abs(m102-3), abs(m120-3)) < 1e-9
special = {"r": r, "raw_delta_deg": delta, "solar": float(solar_angle(delta)),
           "mass_102_meV": m102, "mass_120_meV": m120,
           "phase_distance_in_original_widths": (delta-255)/.1,
           "solar_distance_in_original_widths": (solar_angle(delta)-.31332764764391396)/.0001}
print(json.dumps({"reflection_controls": len(reflections), "max_reflection_error_meV": max(reflections),
                  "broad_phase_T12_range": [float(solar_angle(d)) for d in (250., 260.)],
                  "signed_scan_extrema_meV": observed, "crossings": crossings,
                  "central_mass_crossing": special}, indent=2))
