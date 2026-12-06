"""Gravitation and astrophysics.

The gravitational-compactness parameter Xi_g = G*M/(r*c^2) is a *known*
shared sub-structure, not a result of this project. It is in the corpus as
the baseline that any proposed shared structure has to beat.
"""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ._shorthand import syms

c, G, M, m, r, R, v, t, g, E, rho, rho_crit, H, P, F, Phi_g, dtau_dt, z_red = syms(
    "c G M m r R v t g E rho rho_crit H P F Phi_g dtau_dt z_red"
)

EQUATIONS = [
    Equation(
        eid="grav.newton_force",
        name="Newtonian gravitational force",
        domain="gravitation",
        lhs=F,
        rhs=G * M * m / r**2,
        kind=Kind.LAW,
        regime="weak field, slow motion, point or spherically symmetric masses",
        source="Newton, Principia (1687); any standard mechanics text",
    ),
    Equation(
        eid="grav.field_strength",
        name="Newtonian gravitational field strength",
        domain="gravitation",
        lhs=g,
        rhs=G * M / r**2,
        kind=Kind.LAW,
        regime="weak field; outside a spherically symmetric mass",
        source="standard",
    ),
    Equation(
        eid="grav.potential",
        name="Newtonian gravitational potential",
        domain="gravitation",
        lhs=Phi_g,
        rhs=-G * M / r,
        kind=Kind.DEFINITION,
        regime="weak field; zero of potential at infinity",
        source="standard",
        notes="sign convention matters; not an independent datum next to grav.field_strength",
    ),
    Equation(
        eid="grav.circular_orbit_speed",
        name="circular orbital speed",
        domain="gravitation",
        lhs=v,
        rhs=sp.sqrt(G * M / r),
        kind=Kind.SOLUTION,
        regime="Newtonian two-body problem, circular orbit, m << M",
        source="standard",
    ),
    Equation(
        eid="grav.escape_speed",
        name="escape speed",
        domain="gravitation",
        lhs=v,
        rhs=sp.sqrt(2 * G * M / r),
        kind=Kind.SOLUTION,
        regime="Newtonian, non-relativistic, no drag",
        source="standard",
    ),
    Equation(
        eid="grav.kepler_third",
        name="Kepler's third law (circular orbit)",
        domain="gravitation",
        lhs=t**2,
        rhs=4 * sp.pi**2 * r**3 / (G * M),
        kind=Kind.SOLUTION,
        regime="Newtonian, circular orbit, m << M; t is the orbital period",
        source="standard",
    ),
    Equation(
        eid="grav.schwarzschild_radius",
        name="Schwarzschild radius",
        domain="gravitation",
        lhs=R,
        rhs=2 * G * M / c**2,
        kind=Kind.DEFINITION,
        regime="Schwarzschild geometry; non-rotating, uncharged black hole",
        source="Schwarzschild (1916)",
    ),
    Equation(
        eid="grav.time_dilation_static",
        name="static-observer time dilation factor",
        domain="gravitation",
        lhs=dtau_dt,
        rhs=sp.sqrt(1 - 2 * G * M / (r * c**2)),
        kind=Kind.SOLUTION,
        regime="Schwarzschild geometry, r > 2GM/c^2, static observer, reference at infinity",
        source="standard general relativity text",
    ),
    Equation(
        eid="grav.redshift_static",
        name="gravitational redshift to infinity",
        domain="gravitation",
        lhs=z_red,
        rhs=1 / sp.sqrt(1 - 2 * G * M / (r * c**2)) - 1,
        kind=Kind.SOLUTION,
        regime="Schwarzschild geometry, emitter static at r > 2GM/c^2",
        source="standard general relativity text",
    ),
    Equation(
        eid="grav.friedmann_critical_density",
        name="critical density",
        domain="cosmology",
        lhs=rho_crit,
        rhs=3 * H**2 / (8 * sp.pi * G),
        kind=Kind.DEFINITION,
        regime="FLRW cosmology; H is the Hubble parameter at the chosen epoch",
        source="standard cosmology text",
    ),
    Equation(
        eid="grav.hydrostatic_scale",
        name="central pressure scale of a self-gravitating sphere",
        domain="astrophysics",
        lhs=P,
        rhs=3 * G * M**2 / (8 * sp.pi * R**4),
        kind=Kind.APPROXIMATION,
        regime="uniform-density sphere; order-of-magnitude estimate only",
        source="standard stellar-structure text",
    ),
    Equation(
        eid="grav.virial_energy",
        name="gravitational binding energy of a uniform sphere",
        domain="astrophysics",
        lhs=E,
        rhs=-3 * G * M**2 / (5 * R),
        kind=Kind.SOLUTION,
        regime="uniform density, Newtonian",
        source="standard",
    ),
]
