"""Shell-filling composition: closures from single-particle levels.

This is *known physics* (Mayer-Jensen 1949 for nuclei; Madelung ordering for
atoms) used as an ATLAS control: a composition rule that turns the levels of
the constituents into a property of the composite (a closed, specially stable
shell) without being given the answer.

Two operators:

* :func:`nuclear_closures`: harmonic-oscillator shells split by a spin-orbit
  and an l^2 term, with two parameters (kappa, mu). Closures are the filling
  numbers followed by a gap of at least ``GAP`` oscillator quanta.
* :func:`madelung_closures`: atoms filled in Madelung order (n + l, then n),
  zero free parameters.

Neither reads the list of closures it is later compared with. Parameters of
the nuclear operator are *scanned*, and the share of the (kappa, mu) plane
that reproduces the real set is reported, so a fit to seven numbers by two
tuned knobs is visible as such.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

#: gap (in units of the oscillator spacing) that counts as a closure.
#: Fixed before the first run; sensitivity to it is reported, not tuned.
GAP = 0.5

REAL_MAGIC = (2, 8, 20, 28, 50, 82, 126)
REAL_NOBLE_GAS = (2, 10, 18, 36, 54, 86, 118)


@dataclass(frozen=True)
class Level:
    N: int
    l: int
    two_j: int          # 2j

    @property
    def degeneracy(self) -> int:
        return self.two_j + 1

    def energy(self, kappa: float, mu: float) -> float:
        ls = self.l / 2 if self.two_j == 2 * self.l + 1 else -(self.l + 1) / 2
        return self.N + 1.5 - kappa * (2 * ls + mu * self.l**2)


def levels(max_shell: int = 7) -> list[Level]:
    out = []
    for N in range(max_shell + 1):
        for l in range(N, -1, -2):
            out.append(Level(N, l, 2 * l + 1))
            if l > 0:
                out.append(Level(N, l, 2 * l - 1))
    return out


def nuclear_closures(kappa: float, mu: float, gap: float = GAP, limit: int = 140) -> tuple[int, ...]:
    ls = sorted(levels(), key=lambda lv: lv.energy(kappa, mu))
    cum, out = 0, []
    for lv, nxt in zip(ls, ls[1:]):
        cum += lv.degeneracy
        if cum <= limit and nxt.energy(kappa, mu) - lv.energy(kappa, mu) >= gap:
            out.append(cum)
    return tuple(out)


def madelung_closures(max_n: int = 8, limit: int = 120) -> tuple[int, ...]:
    """Noble-gas-like closures when subshells fill in Madelung order.

    A closure is where a new row of the periodic table begins, i.e. where
    n + l first reaches a new value of the s-subshell (l = 0)."""
    sub = [(n, l) for n in range(1, max_n + 1) for l in range(0, min(n, 4))]
    sub.sort(key=lambda nl: (nl[0] + nl[1], nl[0]))
    cum, out = 0, []
    for (n, l), nxt in zip(sub, sub[1:]):
        cum += 2 * (2 * l + 1)
        if nxt[1] == 0 and cum <= limit:           # next subshell is an s: a period ends
            out.append(cum)
    return tuple(out)


@dataclass
class PlaneScan:
    total: int
    reproduces_all: int
    distinct_sets: int
    best_params: tuple[float, float] | None
    best_hits: int
    sets: dict

    @property
    def share(self) -> float:
        return self.reproduces_all / self.total


def scan_plane(kappas=None, mus=None, gap: float = GAP, target=REAL_MAGIC) -> PlaneScan:
    kappas = np.linspace(0.0, 0.15, 61) if kappas is None else kappas
    mus = np.linspace(0.0, 1.0, 51) if mus is None else mus
    sets: dict[tuple, int] = {}
    total = hits_all = 0
    best, best_hits = None, -1
    for k in kappas:
        for m in mus:
            total += 1
            c = nuclear_closures(float(k), float(m), gap)
            sets[c] = sets.get(c, 0) + 1
            hits = len(set(c) & set(target))
            if all(t in c for t in target):
                hits_all += 1
            if hits > best_hits:
                best, best_hits = (float(k), float(m)), hits
    return PlaneScan(total, hits_all, len(sets), best, best_hits, sets)


# --- atoms: Madelung filling + Hund's rule (iteration 2, 2B1) ---
GROUND_MULT = [2,1,2,1,2,3,4,3,2,1,2,1,2,3,4,3,2,1,2,1,2,3,4,7,6,5,4,3,2,1,2,3,4,3,2,1]
SYMS = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr".split()


def madelung_fill(Z):
    sub = [(n, l) for n in range(1, 8) for l in range(0, min(n, 4))]
    sub.sort(key=lambda nl: (nl[0] + nl[1], nl[0]))
    occ, left = [], Z
    for n, l in sub:
        k = min(left, 2 * (2 * l + 1))
        if k:
            occ.append((n, l, k))
        left -= k
        if not left:
            break
    return occ


def unpaired(occ):
    u = 0
    for n, l, k in occ:
        g = 2 * l + 1
        u += k if k <= g else 2 * g - k       # Hund: single occupancy first
    return u


def ground_multiplicity(Z: int) -> int:
    return unpaired(madelung_fill(Z)) + 1


# --- homonuclear diatomics Li2..Ne2 from valence MO filling (iteration 3, 3N4) ---
# The pi-before-sigma ordering for Z <= 7 is an INPUT from spectroscopy, not derived.
def diatomic(Z: int) -> tuple[float, bool]:
    """Return (bond order, paramagnetic) for the homonuclear diatomic of atomic number Z (3..10)."""
    pi_first = Z <= 7
    sig_s, sig_s_a = (1, +1), (1, -1)
    pi, pi_a, sg, sg_a = (2, +1), (2, -1), (1, +1), (1, -1)
    order = [sig_s, sig_s_a, pi, sg, pi_a, sg_a] if pi_first else [sig_s, sig_s_a, sg, pi, pi_a, sg_a]
    left, bond, anti, unpaired_e = 2 * (Z - 2), 0, 0, 0
    for g, sign in order:
        k = min(left, 2 * g)
        left -= k
        unpaired_e += k if k <= g else 2 * g - k
        if sign > 0:
            bond += k
        else:
            anti += k
    return (bond - anti) / 2, unpaired_e > 0
