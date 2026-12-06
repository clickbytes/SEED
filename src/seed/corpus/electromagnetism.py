"""Electromagnetism."""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ._shorthand import syms

(c, epsilon_0, mu_0, q, q1, q2, r, F, E_field, B, v, m, U_em, mu_mag,
 hbar, e, alpha, omega, nu, lambda_) = syms(
    "c epsilon_0 mu_0 q q1 q2 r F E_field B v m U_em mu_mag "
    "hbar e alpha omega nu lambda_"
)

EQUATIONS = [
    Equation(
        eid="em.coulomb_force",
        name="Coulomb force",
        domain="electromagnetism",
        lhs=F,
        rhs=q1 * q2 / (4 * sp.pi * epsilon_0 * r**2),
        kind=Kind.LAW,
        regime="static point charges in vacuum",
        source="standard",
    ),
    Equation(
        eid="em.point_charge_field",
        name="field of a point charge",
        domain="electromagnetism",
        lhs=E_field,
        rhs=q / (4 * sp.pi * epsilon_0 * r**2),
        kind=Kind.LAW,
        regime="static point charge in vacuum",
        source="standard",
    ),
    Equation(
        eid="em.coulomb_energy",
        name="Coulomb potential energy of two charges",
        domain="electromagnetism",
        lhs=U_em,
        rhs=q1 * q2 / (4 * sp.pi * epsilon_0 * r),
        kind=Kind.SOLUTION,
        regime="static point charges in vacuum; zero of energy at infinity",
        source="standard",
    ),
    Equation(
        eid="em.lorentz_magnetic",
        name="magnetic part of the Lorentz force (v perpendicular to B)",
        domain="electromagnetism",
        lhs=F,
        rhs=q * v * B,
        kind=Kind.SOLUTION,
        regime="point charge, velocity perpendicular to a uniform field",
        source="standard",
    ),
    Equation(
        eid="em.cyclotron_frequency",
        name="cyclotron angular frequency",
        domain="electromagnetism",
        lhs=omega,
        rhs=q * B / m,
        kind=Kind.SOLUTION,
        regime="non-relativistic charged particle in a uniform magnetic field",
        source="standard",
    ),
    Equation(
        eid="em.light_speed_from_vacuum",
        name="speed of light from vacuum constants",
        domain="electromagnetism",
        lhs=c,
        rhs=1 / sp.sqrt(epsilon_0 * mu_0),
        kind=Kind.IDENTITY,
        regime="vacuum; in the post-2019 SI this is a relation among defined and measured constants",
        source="standard",
        notes="not independent data alongside c, epsilon_0, mu_0",
    ),
    Equation(
        eid="em.wave_relation",
        name="wave relation for light in vacuum",
        domain="electromagnetism",
        lhs=c,
        rhs=lambda_ * nu,
        kind=Kind.IDENTITY,
        regime="plane wave in vacuum",
        source="standard",
    ),
    Equation(
        eid="em.fine_structure_definition",
        name="fine-structure constant",
        domain="electromagnetism",
        lhs=alpha,
        rhs=e**2 / (4 * sp.pi * epsilon_0 * hbar * c),
        kind=Kind.DEFINITION,
        regime="low-energy (Thomson) limit; SI form",
        source="standard",
        notes="a definition: reproducing it is not a discovery",
        tags=("baseline",),
    ),
    Equation(
        eid="em.bohr_magneton",
        name="Bohr magneton",
        domain="electromagnetism",
        lhs=mu_mag,
        rhs=e * hbar / (2 * syms("m_e")[0]),
        kind=Kind.DEFINITION,
        regime="natural unit of electronic magnetic moment",
        source="standard",
        tags=("magnetism",),
    ),
]
