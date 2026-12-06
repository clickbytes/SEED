"""Thermodynamics, statistical mechanics, and cosmology."""

from __future__ import annotations

import sympy as sp

from ..equations import Equation, Kind
from ._shorthand import syms

(k_B, T, E, P, V_vol, N_part, S_ent, rho, rho_crit, Omega_m, H, G, c,
 sigma_SB, L_lum, R, u_density, n_density, A_area, hbar, M, W_states, v_rec) = syms(
    "k_B T E P V_vol N_part S_ent rho rho_crit Omega_m H G c "
    "sigma_SB L_lum R u_density n_density A_area hbar M W_states v_rec"
)

EQUATIONS = [
    Equation(
        eid="thermo.ideal_gas",
        name="ideal gas law",
        domain="thermodynamics",
        lhs=P * V_vol,
        rhs=N_part * k_B * T,
        kind=Kind.APPROXIMATION,
        regime="dilute gas, no interactions, classical statistics",
        source="standard",
    ),
    Equation(
        eid="thermo.equipartition",
        name="mean thermal energy per quadratic degree of freedom",
        domain="thermodynamics",
        lhs=E,
        rhs=k_B * T / 2,
        kind=Kind.APPROXIMATION,
        regime="classical equilibrium, quadratic degree of freedom, k_B*T >> level spacing",
        source="standard",
    ),
    Equation(
        eid="thermo.boltzmann_entropy",
        name="Boltzmann entropy",
        domain="thermodynamics",
        lhs=S_ent,
        rhs=k_B * sp.log(W_states),
        kind=Kind.LAW,
        regime="equal a-priori probabilities over W_states microstates",
        source="Boltzmann; Planck",
        tags=("information",),
    ),
    Equation(
        eid="thermo.stefan_boltzmann",
        name="Stefan-Boltzmann law",
        domain="thermodynamics",
        lhs=L_lum,
        rhs=sigma_SB * A_area * T**4,
        kind=Kind.LAW,
        regime="ideal black body of area A_area in equilibrium",
        source="standard",
    ),
    Equation(
        eid="thermo.radiation_energy_density",
        name="black-body energy density",
        domain="thermodynamics",
        lhs=u_density,
        rhs=4 * sigma_SB * T**4 / c,
        kind=Kind.LAW,
        regime="isotropic black-body radiation field",
        source="standard",
    ),
    Equation(
        eid="cosmo.density_parameter",
        name="density parameter",
        domain="cosmology",
        lhs=Omega_m,
        rhs=rho / rho_crit,
        kind=Kind.DEFINITION,
        regime="FLRW cosmology, one component at a time",
        source="standard",
        tags=("baseline",),
    ),
    Equation(
        eid="cosmo.hubble_law",
        name="Hubble-Lemaitre law",
        domain="cosmology",
        lhs=v_rec,
        rhs=H * R,
        kind=Kind.APPROXIMATION,
        regime="low redshift, comoving distances, smooth expansion",
        source="standard",
    ),
    Equation(
        eid="bh.hawking_temperature",
        name="Hawking temperature",
        domain="astrophysics",
        lhs=T,
        rhs=hbar * c**3 / (8 * sp.pi * G * M * k_B),
        kind=Kind.LAW,
        regime="Schwarzschild black hole, semiclassical approximation",
        source="Hawking (1975)",
        tags=("multiscale",),
    ),
    Equation(
        eid="bh.bekenstein_entropy",
        name="Bekenstein-Hawking entropy",
        domain="astrophysics",
        lhs=S_ent,
        rhs=k_B * c**3 * A_area / (4 * G * hbar),
        kind=Kind.LAW,
        regime="event-horizon area A_area, semiclassical approximation",
        source="Bekenstein (1973); Hawking (1975)",
        tags=("information", "multiscale"),
    ),
]
