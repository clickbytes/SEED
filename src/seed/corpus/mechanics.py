"""Classical mechanics and special relativity."""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ._shorthand import syms

(m, v, c, p, E, E_k, F, a, gamma, beta, omega, r, I_moment, L_ang, t,
 W_work, g) = syms(
    "m v c p E E_k F a gamma beta omega r I_moment L_ang t W_work g"
)

EQUATIONS = [
    Equation(
        eid="mech.newton_second",
        name="Newton's second law (constant mass)",
        domain="mechanics",
        lhs=F,
        rhs=m * a,
        kind=Kind.LAW,
        regime="constant mass, inertial frame, v << c",
        source="standard",
    ),
    Equation(
        eid="mech.momentum",
        name="Newtonian momentum",
        domain="mechanics",
        lhs=p,
        rhs=m * v,
        kind=Kind.DEFINITION,
        regime="v << c",
        source="standard",
    ),
    Equation(
        eid="mech.kinetic_energy",
        name="Newtonian kinetic energy",
        domain="mechanics",
        lhs=E_k,
        rhs=m * v**2 / 2,
        kind=Kind.APPROXIMATION,
        regime="v << c; leading term of the relativistic expression",
        source="standard",
    ),
    Equation(
        eid="mech.angular_momentum",
        name="angular momentum of a rigid rotor",
        domain="mechanics",
        lhs=L_ang,
        rhs=I_moment * omega,
        kind=Kind.DEFINITION,
        regime="rigid body about a principal axis",
        source="standard",
    ),
    Equation(
        eid="mech.rotational_energy",
        name="rotational kinetic energy",
        domain="mechanics",
        lhs=E_k,
        rhs=I_moment * omega**2 / 2,
        kind=Kind.SOLUTION,
        regime="rigid body about a principal axis",
        source="standard",
    ),
    Equation(
        eid="rel.lorentz_factor",
        name="Lorentz factor",
        domain="relativity",
        lhs=gamma,
        rhs=1 / sp.sqrt(1 - v**2 / c**2),
        kind=Kind.DEFINITION,
        regime="inertial frames, v < c",
        source="standard",
    ),
    Equation(
        eid="rel.rest_energy",
        name="rest energy",
        domain="relativity",
        lhs=E,
        rhs=m * c**2,
        kind=Kind.LAW,
        regime="massive body at rest; m is the invariant mass",
        source="Einstein (1905)",
    ),
    Equation(
        eid="rel.total_energy",
        name="relativistic total energy",
        domain="relativity",
        lhs=E,
        rhs=m * c**2 / sp.sqrt(1 - v**2 / c**2),
        kind=Kind.LAW,
        regime="free massive particle; invalid for massless particles",
        source="standard",
    ),
    Equation(
        eid="rel.energy_momentum",
        name="energy-momentum relation",
        domain="relativity",
        lhs=E**2,
        rhs=(p * c)**2 + (m * c**2)**2,
        kind=Kind.LAW,
        regime="free particle; holds for m = 0 as well",
        source="standard",
    ),
    Equation(
        eid="rel.relativistic_momentum",
        name="relativistic momentum",
        domain="relativity",
        lhs=p,
        rhs=m * v / sp.sqrt(1 - v**2 / c**2),
        kind=Kind.LAW,
        regime="free massive particle",
        source="standard",
    ),
    Equation(
        eid="rel.beta_definition",
        name="dimensionless speed",
        domain="relativity",
        lhs=beta,
        rhs=v / c,
        kind=Kind.DEFINITION,
        regime="always",
        source="standard",
        tags=("baseline",),
    ),
]
