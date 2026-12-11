"""Outward intervals for the exact-angle spectral-moment formula."""
import json
import math
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
down = lambda x: math.nextafter(x, -math.inf)
up = lambda x: math.nextafter(x, math.inf)


class I:
    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi

    def __add__(self, y):
        y = y if isinstance(y, I) else I(y)
        return I(down(self.lo+y.lo), up(self.hi+y.hi))

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self+-y

    def __rsub__(self, y):
        return y+-self

    def __mul__(self, y):
        y = y if isinstance(y, I) else I(y)
        ends = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(down(min(ends)), up(max(ends)))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = y if isinstance(y, I) else I(y)
        assert y.lo*y.hi > 0
        return self*I(down(1/y.hi), up(1/y.lo))

    def __rtruediv__(self, y):
        return I(y)/self

    def square(self):
        lo = 0 if self.lo <= 0 <= self.hi else min(self.lo*self.lo, self.hi*self.hi)
        hi = max(self.lo*self.lo, self.hi*self.hi)
        return I(max(0., down(lo)), up(hi))

    def sqrt(self):
        assert self.lo >= 0
        return I(max(0., down(math.sqrt(self.lo))), up(math.sqrt(self.hi)))


def dec(string):
    x = float(string)
    return I(down(x), up(x))


def product(z, w):
    x, y = z
    a, b = w
    return x*a-y*b, x*b+y*a


solar, atm, reactor = map(dec, ("0.31332764764391396", "0.447", "0.02270457184752106"))
tau3 = (1-atm)*(1-reactor)
raw_cos = (I(2).sqrt()-I(6).sqrt())/4
raw_sin = (I(2).sqrt()+I(6).sqrt())/4
mass3 = dec("0.002514").sqrt()*1000


def formula(r, alpha_sign):
    l3 = 2/((I(5)/6)*r+(1-r)*tau3)
    l2 = r*l3
    eps = l3*r.sqrt()/6
    real_x = ((1+r)*l3-4-25*eps.square())/8
    imag_x = alpha_sign*(eps.square()-real_x.square()).sqrt()
    # G = (H M)_{tau,tau} = 4+4 conjugate(x).
    Gre, Gim = 4+4*real_x, -4*imag_x
    # Direction of U_tau2²/U_tau3² is conj(l3-G)*(G-l2).
    tau_direction = product((l3-Gre, Gim), (Gre-l2, Gim))
    # Direction of ((Ve2/Ve3)/(Vtau2/Vtau3))²,
    # ignoring real factors that are positive after squaring.
    v_tau2 = (-(1-solar).sqrt()*atm.sqrt()-solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()*raw_cos,
              -solar.sqrt()*(1-atm).sqrt()*reactor.sqrt()*raw_sin)
    electron = product((raw_cos, raw_sin), (v_tau2[0], -v_tau2[1]))
    phase = product(product(electron, electron), tau_direction)
    cos = phase[0]/(phase[0].square()+phase[1].square()).sqrt()
    A = mass3*r.sqrt()*solar*(1-reactor)
    B = mass3*reactor
    return (A.square()+B.square()+2*A*B*cos).sqrt()


def enclosure(n, sign):
    lo, hi = math.inf, -math.inf
    for k in range(n):
        start = (I(290*n+18*k)/(10000*n)).lo
        end = (I(290*n+18*(k+1))/(10000*n)).hi
        bounds = formula(I(start, end), sign)
        lo, hi = min(lo, bounds.lo), max(hi, bounds.hi)
    return [lo, hi]


base = runpy.run_path(str(ROOT / "2026-12-11-iter224" / "profile_max_mee.py"))
audit = base["AUDIT"]
checks = []
for r in (.029, .0299, .0308):
    t3 = (1-.447)*(1-.02270457184752106)
    l3 = 2/((5/6)*r+(1-r)*t3)
    epsilon = l3*np.sqrt(r)/6
    alpha = np.arccos(((1+r)*l3-4-25*epsilon**2)/(8*epsilon))
    A, B = np.array([0, 1, -1]), np.array([1, 2, 0])
    a = np.sqrt(.002514)*1000*np.sqrt(r)*.31332764764391396*(1-.02270457184752106)
    b = np.sqrt(.002514)*1000*.02270457184752106
    s12, s23, s13 = np.sqrt([.31332764764391396, .447, .02270457184752106])
    c12, c23 = np.sqrt(1-np.array([s12, s23])**2)
    cp = np.exp(1j*np.deg2rad(105.))
    for sign in (1, -1):
        m = np.outer(A, A)+epsilon*np.exp(1j*sign*alpha)*np.outer(B, B)
        U, _, _ = audit["takagi_by_hermitian_eigensystem"](m)
        z = (s12/s13*cp*U[2, 1]/U[2, 2]*c23/(-c12*s23-s12*c23*s13*cp))**2
        mass = abs(a*z/abs(z)+b)
        point = formula(I(down(r), up(r)), sign)
        assert point.lo-1e-12 <= mass <= point.hi+1e-12
        checks.append({"r": r, "sign_alpha_relative_to_raw_delta": sign,
                       "takagi_meV": float(mass), "formula_interval_meV": [point.lo, point.hi]})


rows = [{"cells": n, "equal_sign_meV": enclosure(n, 1), "opposite_sign_meV": enclosure(n, -1)}
        for n in (1024, 4096, 16384)]
print(json.dumps({"enclosures": rows, "takagi_controls": checks}, indent=2))
