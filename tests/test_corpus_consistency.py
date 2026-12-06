"""Internal-consistency audit: derive corpus entries from other entries.

Independent of anyone's memory of the textbook: if two entries disagree, one
has a wrong factor. Each test rebuilds one law from others.
"""

import json
from pathlib import Path

import pytest
import sympy as sp

from seed.corpus import load
from seed.split import assign
from seed.symbols import REGISTRY

CP = load()
S = {s.name: s.sym for s in REGISTRY}


def rhs(eid):
    return sp.sympify(CP[eid].rhs)


def lhs(eid):
    return sp.sympify(CP[eid].lhs)


def zero(expr):
    return sp.simplify(sp.sympify(expr)) == 0


def test_circular_orbit_from_field_and_centripetal():
    g_field = rhs("grav.field_strength")                  # g = GM/r^2
    v2 = g_field * S["r"]            # centripetal: v^2 / r = g  ->  v^2 = g r
    assert zero(rhs("mech.centripetal_accel").subs(S["v"] ** 2, v2) - g_field)
    assert zero(rhs("grav.circular_orbit_speed") ** 2 - v2)


def test_kepler_third_from_orbit_speed():
    period = 2 * sp.pi * S["r"] / rhs("grav.circular_orbit_speed")
    assert zero(rhs("grav.kepler_third") - period**2)


def test_escape_speed_is_c_at_the_schwarzschild_radius():
    assert zero(rhs("grav.escape_speed").subs(S["r"], rhs("grav.schwarzschild_radius")) - S["c"])


def test_energy_momentum_from_total_energy_and_momentum():
    E, p = rhs("rel.total_energy"), rhs("rel.relativistic_momentum")
    assert zero(E**2 - (p * S["c"]) ** 2 - (S["m"] * S["c"] ** 2) ** 2)


def test_relativistic_kinetic_energy_has_the_newtonian_limit():
    ek = rhs("rel.kinetic_energy")
    leading = sp.series(ek, S["v"], 0, 4).removeO()
    assert zero(leading - rhs("mech.kinetic_energy"))


def test_time_dilation_is_gamma_times_proper_time():
    assert zero(rhs("rel.time_dilation") - S["dt_proper"] * rhs("rel.lorentz_factor"))


def test_hawking_temperature_from_bekenstein_entropy():
    M, c, G, hb, kB = S["M"], S["c"], S["G"], S["hbar"], S["k_B"]
    area = 4 * sp.pi * (2 * G * M / c**2) ** 2
    entropy = rhs("bh.bekenstein_entropy").subs(S["A_area"], area)
    T = 1 / sp.diff(entropy, M) * c**2          # dE = T dS with E = M c^2
    assert zero(T - rhs("bh.hawking_temperature"))


def test_hydrogen_ground_state_from_bohr_radius():
    a0 = rhs("qm.bohr_radius")
    e, eps0 = S["e"], S["epsilon_0"]
    ground = rhs("qm.hydrogen_energy").subs({S["Z"]: 1, S["n"]: 1})
    assert zero(ground + e**2 / (8 * sp.pi * eps0 * a0))


def test_rydberg_energy_matches_hydrogen_ground_state_via_alpha():
    ground = rhs("qm.hydrogen_energy").subs({S["Z"]: 1, S["n"]: 1})
    alpha = rhs("em.fine_structure_definition")
    assert zero(rhs("qm.rydberg_energy").subs(S["alpha"], alpha) + ground)


def test_rms_speed_is_equipartition_for_three_degrees_of_freedom():
    kinetic = S["m"] * rhs("thermo.rms_speed") ** 2 / 2
    assert zero(kinetic - 3 * rhs("thermo.equipartition"))


def test_critical_density_is_flat_friedmann_without_lambda():
    fr = rhs("cosmo.friedmann").subs({S["k_curv"]: 0, S["Lambda"]: 0})
    assert zero(sp.solve(sp.Eq(S["H"] ** 2, fr), S["rho"])[0] - rhs("grav.friedmann_critical_density"))


def test_de_sitter_is_friedmann_with_only_lambda():
    fr = rhs("cosmo.friedmann").subs({S["rho"]: 0, S["k_curv"]: 0})
    assert zero(fr - rhs("cosmo.de_sitter"))


def test_blackbody_energy_density_from_stefan_boltzmann():
    flux = rhs("thermo.stefan_boltzmann") / S["A_area"]
    assert zero(rhs("thermo.radiation_energy_density") - 4 * flux / S["c"])


def test_plane_wave_intensity_is_c_times_total_energy_density():
    u = 2 * rhs("em.electric_energy_density")            # electric = magnetic energy in a wave
    assert zero(rhs("em.poynting_plane_wave") - S["c"] * u)


def test_coulomb_energy_is_minus_the_integral_of_the_force():
    U = rhs("em.coulomb_energy")
    assert zero(sp.diff(U, S["r"]) + rhs("em.coulomb_force"))


def test_newtonian_potential_gradient_is_field_strength():
    assert zero(sp.diff(rhs("grav.potential"), S["r"]) - rhs("grav.field_strength"))


def test_free_fall_speed_from_constant_acceleration():
    t_of = sp.solve(sp.Eq(S["h_ht"], S["g"] * S["t"] ** 2 / 2), S["t"])[0]
    assert zero(S["g"] * t_of - rhs("mech.free_fall_speed"))


def test_pendulum_period_from_oscillator_frequency():
    omega = rhs("mech.sho_frequency").subs(S["k_spr"], S["m"] * S["g"] / S["l_len"])
    assert zero(2 * sp.pi / omega - rhs("mech.pendulum_period"))


def test_de_broglie_of_a_photon_matches_energy_over_c():
    p = rhs("wave.photon_momentum").subs(S["E"], S["h"] * S["nu"])
    assert zero(rhs("qm.de_broglie").subs(S["p"], p) - S["c"] / S["nu"])


def test_larmor_frequency_is_half_the_cyclotron_frequency():
    cyc = rhs("em.cyclotron_frequency").subs({S["q"]: S["e"], S["m"]: S["m_e"]})
    assert zero(rhs("qm.larmor_frequency") - cyc / 2)


def test_tidal_acceleration_is_gradient_of_field_times_radius():
    tidal = -sp.diff(rhs("grav.field_strength"), S["r"]) * S["R"]
    assert zero(rhs("astro.tidal_acceleration") - tidal)


def test_vis_viva_limits():
    v2 = rhs("astro.vis_viva")
    assert zero(v2.subs(S["a_semi"], S["r"]) - rhs("grav.circular_orbit_speed") ** 2)
    assert zero(sp.limit(v2, S["a_semi"], sp.oo) - rhs("grav.escape_speed") ** 2)


def test_relativistic_doppler_to_first_order():
    f = rhs("rel.doppler_recession")
    lead = sp.series(f, S["v"], 0, 2).removeO()
    assert zero(lead - S["f_src"] * (1 - S["v"] / S["c"]))


def test_split_is_frozen():
    frozen = json.loads((Path(__file__).resolve().parents[1] / "data/splits/corpus-split-v1.json").read_text())
    now = assign(CP)
    old = frozen["assignment"]
    assert {k: v for k, v in now.items() if k in old} == old, "split changed for existing equations"
    assert 0.15 < sum(v == "heldout" for v in now.values()) / len(now) < 0.4
