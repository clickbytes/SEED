"""Iteration 132: independent Lorentz- and gauge-invariant operators of the Standard Model fields, by mass dimension.

Hilbert series, method of Henning, Lu, Melia and Murayama (arXiv 1512.03433): the integral over the Lorentz and gauge
groups of (1/P) PE[single-particle characters], equations of motion removed in the characters, total derivatives
removed by 1/P. The integral is an exact average over a grid of roots of unity larger than the highest power occurring.
Grading variable t = half the mass dimension. Fields: H, Q, u^c, d^c, L, e^c (no right-handed neutrino), G, W, B.
Run: python hilbert132.py DMAX [NGEN [D0]]   (D0 switches derivatives off: the count without equations of motion
and without removal of total derivatives, so that field-strength terms are all counted).
"""
from __future__ import annotations

import sys
import time

import numpy as np

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
NG = int(sys.argv[2]) if len(sys.argv) > 2 else 1
DERIV = not (len(sys.argv) > 3 and sys.argv[3] == "D0")
M = 2 * DMAX                                    # highest power of t kept

# grid sizes: strictly larger than the largest power that can occur at dimension DMAX (see the plan)
NA = DMAX + 3                                   # Lorentz, each SU(2): fields <= DMAX, Haar 2
NZ = DMAX + 4                                   # SU(3), each torus variable: fields <= DMAX, Haar 3
NY = DMAX + 3                                   # SU(2) weak: fields <= DMAX, Haar 2
NU = 4 * DMAX + 1                               # hypercharge in sixths: |sum| <= 4 DMAX (e^c carries 6 per 3/2)


def roots(n):
    return np.exp(2j * np.pi * np.arange(n) / n)


def su2(j2, y):                                  # character of spin j2/2
    return sum(y ** (j2 - 2 * k) for k in range(j2 + 1))


def su3(rep, z1, z2):
    f = z1 + z2 / z1 + 1 / z2; fb = 1 / z1 + z1 / z2 + z2
    return {"1": np.ones_like(z1), "3": f, "3b": fb, "8": f * fb - 1}[rep]


# fields: name, 2 x dimension, Lorentz (2jL, 2jR), SU(3), 2 x weak isospin, hypercharge in sixths, statistics, copies
F = [("H", 2, (0, 0), "1", 1, 3, +1, 1), ("H*", 2, (0, 0), "1", 1, -3, +1, 1)]
for name, col, iso, yy in (("Q", "3", 1, 1), ("uc", "3b", 0, -4), ("dc", "3b", 0, 2), ("L", "1", 1, -3), ("ec", "1", 0, 6)):
    conj = {"3": "3b", "3b": "3", "1": "1"}[col]
    F.append((name, 3, (1, 0), col, iso, yy, -1, NG)); F.append((name + "*", 3, (0, 1), conj, iso, -yy, -1, NG))
for name, col, iso in (("G", "8", 0), ("W", "1", 2), ("B", "1", 0)):
    F.append((name + "L", 4, (2, 0), col, iso, 0, +1, 1)); F.append((name + "R", 4, (0, 2), col, iso, 0, +1, 1))


def series_mul(a, b):
    out = np.zeros_like(a)
    for i in range(M + 1):
        if not np.any(b[..., i]):
            continue
        out[..., i:] += a[..., : M + 1 - i] * b[..., i: i + 1]
    return out


def lorentz_parts(r):
    """Single-particle Lorentz characters at x^r, as series in t: dict (2jL, 2jR) -> array (NA, NA, M+1); and 1/P at r = 1."""
    ia = (np.arange(NA) * r) % NA
    a = roots(NA)[ia][:, None]; b = roots(NA)[ia][None, :]
    w = [a * b, a / b, b / a, 1 / (a * b)]
    P = np.zeros((NA, NA, M + 1), dtype=complex); P[..., 0] = 1
    invP = np.zeros_like(P); invP[..., 0] = 1
    step = 2 * r                                 # D^r = t^(2r)
    if DERIV:
        for wi in w:                             # P = prod 1/(1 - D^r w), 1/P = prod (1 - D^r w)
            g = np.zeros_like(P)
            for k in range(0, M // step + 1):
                g[..., k * step] = wi ** k
            P = series_mul(P, g)
            h = np.zeros_like(P); h[..., 0] = 1
            if step <= M:
                h[..., step] = -wi
            invP = series_mul(invP, h)

    def poly(terms):                             # terms: list of (power of D, array)
        s = np.zeros_like(P)
        for k, arr in terms:
            if DERIV or k == 0:
                if k * step <= M:
                    s[..., k * step] += arr
        return series_mul(P, s)
    one = np.ones((NA, NA), dtype=complex)
    cL = lambda j: su2(j, a) * one; cR = lambda j: su2(j, b) * one
    out = {(0, 0): poly([(0, one), (2, -one)]),
           (1, 0): poly([(0, cL(1)), (1, -cR(1))]), (0, 1): poly([(0, cR(1)), (1, -cL(1))]),
           (2, 0): poly([(0, cL(2)), (1, -cL(1) * cR(1)), (2, one)]), (0, 2): poly([(0, cR(2)), (1, -cL(1) * cR(1)), (2, one)])}
    return out, invP


def run():
    t0 = time.time()
    rmax = M // 2
    lor = {}; invP = None
    for r in range(1, rmax + 1):
        lor[r], ip = lorentz_parts(r)
        if r == 1:
            invP = ip
    z = roots(NZ); y = roots(NY); u = roots(NU)
    a = roots(NA)[:, None]; b = roots(NA)[None, :]
    haar_l = (1 - a ** 2) * (1 - b ** 2)
    z1 = z[:, None]; z2 = z[None, :]
    haar3 = (1 - z1 * z2) * (1 - z1 ** 2 / z2) * (1 - z2 ** 2 / z1)
    haar2 = 1 - y ** 2
    total = np.zeros(M + 1, dtype=complex)
    c3 = {}; c2 = {}
    for r in range(1, rmax + 1):
        iz = (np.arange(NZ) * r) % NZ; iy = (np.arange(NY) * r) % NY
        zz1 = z[iz][:, None]; zz2 = z[iz][None, :]
        for rep in ("1", "3", "3b", "8"):
            c3[rep, r] = su3(rep, zz1, zz2) * np.ones((NZ, NZ))
        for iso in (0, 1, 2):
            c2[iso, r] = su2(iso, y[iy])
    for ju in range(NU):
        L = np.zeros((NA, NA, NZ, NZ, NY, M + 1), dtype=complex)
        for name, d2, lo, col, iso, yy, stat, copies in F:
            for r in range(1, M // d2 + 1):
                sign = 1.0 if (stat > 0 or r % 2 == 1) else -1.0
                ph = u[(ju * r) % NU] ** yy
                ser = np.zeros((NA, NA, M + 1), dtype=complex)
                ser[..., d2 * r:] = lor[r][lo][..., : M + 1 - d2 * r]        # field weight t^(d2 r)
                L += (copies * sign * ph / r) * ser[:, :, None, None, None, :] * c3[col, r][None, None, :, :, None, None] * c2[iso, r][None, None, None, None, :, None]
        E = np.zeros_like(L); E[..., 0] = 1                               # exp of the series L (L has no constant term)
        for n in range(1, M + 1):
            acc = np.zeros(L.shape[:-1], dtype=complex)
            for k in range(1, n + 1):
                acc += k * L[..., k] * E[..., n - k]
            E[..., n] = acc / n
        G = np.zeros_like(E)
        for i in range(M + 1):
            if np.any(invP[..., i]):
                G[..., i:] += E[..., : M + 1 - i] * invP[:, :, None, None, None, i: i + 1]
        w = haar_l[:, :, None, None, None] * haar3[None, None, :, :, None] * haar2[None, None, None, None, :]
        total += (G * w[..., None]).reshape(-1, M + 1).mean(0)
    total /= NU
    return total, time.time() - t0


if __name__ == "__main__":
    tot, sec = run()
    print(f"generations {NG}; derivatives {'on' if DERIV else 'off'}; grids Lorentz {NA}x{NA}, SU(3) {NZ}x{NZ}, SU(2) {NY}, U(1) {NU}; time {sec:.0f} s")
    for n in range(2, M + 1):
        v = tot[n]
        if abs(v) > 1e-6 or n % 2 == 0:
            print(f"   dimension {n / 2:g}: {v.real:.6f}   (imaginary part {abs(v.imag):.1e})")
