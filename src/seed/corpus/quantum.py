"""Quantum mechanics and atomic physics."""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ._shorthand import syms

(hbar, h, c, m, m_e, e, epsilon_0, p, E, omega, nu, lambda_, r, n, Z,
 k_B, T, alpha) = syms(
    "hbar h c m m_e e epsilon_0 p E omega nu lambda_ r n Z k_B T alpha"
)

EQUATIONS = [
    Equation(
        eid="qm.planck_quantum",
        name="photon energy",
        domain="quantum",
        lhs=E,
        rhs=hbar * omega,
        kind=Kind.LAW,
        regime="single quantum of a mode of angular frequency omega",
        source="Planck (1900); Einstein (1905)",
    ),
    Equation(
        eid="qm.de_broglie",
        name="de Broglie wavelength",
        domain="quantum",
        lhs=lambda_,
        rhs=h / p,
        kind=Kind.LAW,
        regime="free particle; non-relativistic or relativistic momentum as appropriate",
        source="de Broglie (1924)",
    ),
    Equation(
        eid="qm.compton_wavelength",
        name="Compton wavelength",
        domain="quantum",
        lhs=lambda_,
        rhs=h / (m * c),
        kind=Kind.DEFINITION,
        regime="massive particle",
        source="standard",
    ),
    Equation(
        eid="qm.bohr_radius",
        name="Bohr radius",
        domain="atomic",
        lhs=r,
        rhs=4 * sp.pi * epsilon_0 * hbar**2 / (m_e * e**2),
        kind=Kind.SOLUTION,
        regime="non-relativistic hydrogen, infinite nuclear mass, Z = 1",
        source="standard",
    ),
    Equation(
        eid="qm.hydrogen_energy",
        name="hydrogen-like energy levels",
        domain="atomic",
        lhs=E,
        rhs=-m_e * e**4 * Z**2 / (32 * sp.pi**2 * epsilon_0**2 * hbar**2 * n**2),
        kind=Kind.SOLUTION,
        regime="non-relativistic one-electron atom, infinite nuclear mass, no spin-orbit",
        source="standard",
    ),
    Equation(
        eid="qm.rydberg_energy",
        name="Rydberg energy via alpha",
        domain="atomic",
        lhs=E,
        rhs=alpha**2 * m_e * c**2 / 2,
        kind=Kind.IDENTITY,
        regime="same content as qm.hydrogen_energy at Z = n = 1, rewritten with alpha",
        source="standard",
        notes="example of notation-level compression only (level I)",
        tags=("baseline", "rewrite-of:qm.hydrogen_energy"),
    ),
    Equation(
        eid="qm.harmonic_levels",
        name="harmonic-oscillator levels",
        domain="quantum",
        lhs=E,
        rhs=hbar * omega * (n + sp.Rational(1, 2)),
        kind=Kind.SOLUTION,
        regime="one-dimensional quantum harmonic oscillator",
        source="standard",
    ),
    Equation(
        eid="qm.thermal_wavelength",
        name="thermal de Broglie wavelength",
        domain="quantum",
        lhs=lambda_,
        rhs=h / sp.sqrt(2 * sp.pi * m * k_B * T),
        kind=Kind.DEFINITION,
        regime="ideal non-relativistic gas in equilibrium",
        source="standard",
    ),
    Equation(
        eid="qm.photon_energy_nu",
        name="photon energy in terms of frequency",
        domain="quantum",
        lhs=E,
        rhs=h * nu,
        kind=Kind.IDENTITY,
        regime="same statement as qm.planck_quantum with omega = 2*pi*nu",
        source="standard",
        tags=("rewrite-of:qm.planck_quantum",),
    ),
]
