"""Alignment-102 spectral reduction, compared at common 120 ratios."""
import contextlib
from itertools import product as combinations
import io
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter252/enclose.py"))
I, dec, down, up = (prior[k] for k in ("I", "dec", "down", "up"))
product, solar, atm, reactor, tau3 = (prior[k] for k in ("product", "solar", "atm", "reactor", "tau3"))
raw_cos, raw_sin, mass3 = (prior[k] for k in ("raw_cos", "raw_sin", "mass3"))
audit = prior["audit"]


def roots(r):
    S = (I(5)/6)*r+(1-r)*tau3
    c = 1+r-S
    k = (I(5)/36)*r
    disc = (c.square()-8*k).sqrt()
    return 4/(c+disc), (c+disc)/(2*k)


def prefactor():
    v_tau2 = (-(1-solar).sqrt()*atm.sqrt()-solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()*raw_cos,
              -solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()*raw_sin)
    electron = product((raw_cos, raw_sin), (v_tau2[0], -v_tau2[1]))
    return product(electron, electron)


left = prefactor()
dot = [[2, -2], [-2, 5]]
tau = [-1, 2]


def formula(r, alpha_sign):
    l3 = roots(r)[0]
    l2 = r*l3
    eps = l3*r.sqrt()/6
    real_x = ((1+r)*l3-4-25*eps.square())/8
    imag_x = alpha_sign*(eps.square()-real_x.square()).sqrt()
    coeff = ((I(1), I(0)), (real_x, imag_x))
    gre, gim = I(0), I(0)
    # (vv^T)(ww^T)(zz^T) = v(v·w)(w·z)z^T.
    for i, j, k in combinations((0, 1), repeat=3):
        x, y = product(product(coeff[i], (coeff[j][0], -coeff[j][1])), coeff[k])
        multiplier = tau[i]*dot[i][j]*dot[j][k]*tau[k]
        gre, gim = gre+multiplier*x, gim+multiplier*y
    mre, mim = 1+4*real_x, 4*imag_x
    phase = product(left, product((l3*mre-gre, gim-l3*mim), (gre-l2*mre, gim-l2*mim)))
    cs_rel = phase[0]/(phase[0].square()+phase[1].square()).sqrt()
    A = mass3*r.sqrt()*solar*(1-reactor)
    B = mass3*reactor
    return (A.square()+B.square()+2*A*B*cs_rel).sqrt()


def simple_check(r, align, sign):
    ss12, ss23, ss13 = .31332764764391396, .447, .02270457184752106
    stau3 = (1-ss23)*(1-ss13)
    if align == 0:
        S = r*5/6+(1-r)*stau3
        c, k = 1+r-S, 5*r/36
        l3 = 4/(c+np.sqrt(c*c-8*k))
    else:
        l3 = 2/(r*5/6+(1-r)*stau3)
    eps = l3*np.sqrt(r)/6
    cos = ((1+r)*l3-4-25*eps*eps)/(8*eps)
    alpha = sign*np.arccos(cos)
    a = np.array([0, 1, -1])
    b = np.array([1, 0, 2]) if align == 0 else np.array([1, 2, 0])
    matrix = np.outer(a, a)+eps*np.exp(1j*alpha)*np.outer(b, b)
    U, spectrum, _ = audit["takagi_by_hermitian_eigensystem"](matrix)
    np.testing.assert_allclose(spectrum[1:]**2, l3*np.array([r, 1]), atol=1e-12)
    assert abs(abs(U[2, 2])**2-stau3) < 1e-12
    s12, s23, s13 = np.sqrt([ss12, ss23, ss13])
    c12, c23 = np.sqrt(1-np.array([ss12, ss23]))
    cp = np.exp(1j*np.deg2rad(105.))
    z = (s12/s13*cp*U[2, 1]/U[2, 2]*c23/(-c12*s23-s12*c23*s13*cp))**2
    m3 = np.sqrt(.002514)*1000
    mass = abs(m3*np.sqrt(r)*ss12*(1-ss13)*z/abs(z)+m3*ss13)
    enclosure = (formula if align == 0 else prior["formula"])(I(down(r), up(r)), sign)
    assert enclosure.lo-1e-12 <= mass <= enclosure.hi+1e-12
    return {"tau_eigenvalue": float(l3), "epsilon": float(eps), "alpha_deg": float(np.degrees(alpha)),
            "mass_meV": float(mass)}


def extrema(cells=4096):
    result = {key: [np.inf, -np.inf] for key in ("epsilon_lower_root", "epsilon_higher_root",
            "cos_alpha_higher_root", "mass102_equal", "mass102_opposite")}
    for k in range(cells):
        r = I((I(290*cells+18*k)/(10000*cells)).lo, (I(290*cells+18*(k+1))/(10000*cells)).hi)
        lower, higher = roots(r)
        low_eps, high_eps = [root*r.sqrt()/6 for root in (lower, higher)]
        high_cos = ((1+r)*higher-4-25*high_eps.square())/(8*high_eps)
        for key, interval in [("epsilon_lower_root", low_eps), ("epsilon_higher_root", high_eps),
                              ("cos_alpha_higher_root", high_cos),
                              ("mass102_equal", formula(r, 1)), ("mass102_opposite", formula(r, -1))]:
            result[key] = [min(result[key][0], interval.lo), max(result[key][1], interval.hi)]
    return result


def differences(cells=4096):
    pairs = list(combinations((1, -1), repeat=2))
    result = {f"{a},{b}": [np.inf, -np.inf] for a, b in pairs}
    for k in range(cells):
        r = I((I(290*cells+18*k)/(10000*cells)).lo, (I(290*cells+18*(k+1))/(10000*cells)).hi)
        m102 = {sign: formula(r, sign) for sign in (1, -1)}
        m120 = {sign: prior["formula"](r, sign) for sign in (1, -1)}
        for a, b in pairs:
            key = f"{a},{b}"
            interval = m102[a]-m120[b]
            result[key] = [min(result[key][0], interval.lo), max(result[key][1], interval.hi)]
    return result


point = json.loads((ROOT / "2026-12-11-iter221" / "output-midpoint.txt")
                   .read_text(encoding="utf-8-sig"))["witnesses"][0]
ratios = [.029, .0299, .0308, point["physical"][5]]
rows = [{"ratio": r, "alpha_sign_for_raw_positive_delta": sign,
         "alignment102": simple_check(r, 0, sign), "alignment120": simple_check(r, 1, sign)}
        for r in ratios for sign in (1, -1)]
print(json.dumps({"enclosures": extrema(), "common_ratio_mass_102_minus_120_meV": differences(),
                  "takagi_common_ratio_controls": rows}, indent=2))
