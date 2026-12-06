"""Registry of physical symbols: dimension, optional value, provenance.

Rules enforced here (see docs/methodology.md):

* every symbol used by a corpus equation must be registered;
* a numeric value is optional, but when present it must carry a source and
  either an uncertainty or an ``exact`` flag (SI-defined constants are exact
  by definition, which is a statement about units, not about physics);
* ``dimensionless=True`` symbols are the preferred search space.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterator

import sympy as sp

from .dimensions import DIMENSIONLESS, Dimension, named


@dataclass(frozen=True, slots=True)
class Symbol:
    """A named physical quantity."""

    name: str
    dimension: Dimension
    description: str
    value: float | None = None
    #: standard uncertainty in the same units as ``value``
    uncertainty: float | None = None
    #: True for SI-defined constants whose numeric value is exact by definition
    exact: bool = False
    source: str | None = None
    #: free-form notes: renormalisation scheme, convention, applicability
    notes: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)

    @property
    def sym(self) -> sp.Symbol:
        """Sympy symbol, positive where that is physically safe."""
        positive = "may_be_negative" not in self.tags
        return sp.Symbol(self.name, positive=positive or None)

    @property
    def is_dimensionless(self) -> bool:
        return self.dimension.is_dimensionless

    def __str__(self) -> str:
        return self.name


class Registry:
    """Mutable collection of :class:`Symbol`, keyed by name."""

    def __init__(self) -> None:
        self._items: dict[str, Symbol] = {}

    def add(self, symbol: Symbol) -> Symbol:
        if symbol.name in self._items:
            raise ValueError(f"symbol {symbol.name!r} already registered")
        if symbol.value is not None and symbol.source is None:
            raise ValueError(f"symbol {symbol.name!r} has a value but no source")
        if symbol.value is not None and symbol.uncertainty is None and not symbol.exact:
            raise ValueError(
                f"symbol {symbol.name!r} has a value but neither uncertainty nor exact=True"
            )
        self._items[symbol.name] = symbol
        return symbol

    def define(
        self,
        name: str,
        dimension: Dimension | str,
        description: str,
        **kwargs,
    ) -> Symbol:
        dim = named(dimension) if isinstance(dimension, str) else dimension
        return self.add(Symbol(name=name, dimension=dim, description=description, **kwargs))

    def __getitem__(self, name: str) -> Symbol:
        try:
            return self._items[name]
        except KeyError:
            raise KeyError(f"symbol {name!r} is not registered") from None

    def __contains__(self, name: object) -> bool:
        return name in self._items

    def __iter__(self) -> Iterator[Symbol]:
        return iter(self._items.values())

    def __len__(self) -> int:
        return len(self._items)

    def names(self) -> list[str]:
        return sorted(self._items)

    def dimensionless(self) -> list[Symbol]:
        return [s for s in self if s.is_dimensionless]


# --------------------------------------------------------------------------
# Default registry
#
# CODATA-style values below are placeholders with the right magnitude for
# plumbing tests. Before any numeric claim is made they must be replaced by
# sourced values; see docs/methodology.md, "Data hygiene".
# --------------------------------------------------------------------------

REGISTRY = Registry()
_D = REGISTRY.define

# -- universal constants ---------------------------------------------------
_D("c", "velocity", "speed of light in vacuum",
   value=299_792_458.0, exact=True, source="SI definition (2019)")
_D("G", "gravitational_constant", "Newtonian constant of gravitation",
   value=6.6743e-11, uncertainty=1.5e-15,
   source="CODATA 2022 (data/codata-2022/allascii.txt)")
_D("hbar", "action", "reduced Planck constant",
   value=1.054_571_817e-34, exact=True, source="derived from SI-defined h")
_D("h", "action", "Planck constant",
   value=6.626_070_15e-34, exact=True, source="SI definition (2019)")
_D("k_B", "entropy", "Boltzmann constant",
   value=1.380_649e-23, exact=True, source="SI definition (2019)")
_D("e", "charge", "elementary charge",
   value=1.602_176_634e-19, exact=True, source="SI definition (2019)")
_D("epsilon_0", "permittivity", "vacuum electric permittivity",
   value=8.8541878188e-12, uncertainty=1.4e-21,
   source="CODATA 2022 (data/codata-2022/allascii.txt)")
_D("mu_0", "permeability", "vacuum magnetic permeability",
   value=1.25663706127e-06, uncertainty=2e-16,
   source="CODATA 2022 (data/codata-2022/allascii.txt)")
_D("Lambda", "curvature", "cosmological constant")
_D("sigma_SB", Dimension.of(M=1, T=-3, Theta=-4), "Stefan-Boltzmann constant",
   value=5.670_374_419e-8, exact=True, source="derived from SI-defined constants")

# -- particle properties ---------------------------------------------------
_D("m_e", "mass", "electron mass",
   value=9.1093837139e-31, uncertainty=2.8e-40,
   source="CODATA 2022 (data/codata-2022/allascii.txt)")
_D("m_p", "mass", "proton mass",
   value=1.67262192595e-27, uncertainty=5.2e-37,
   source="CODATA 2022 (data/codata-2022/allascii.txt)")

# -- dimensionless parameters (preferred search space) ---------------------
_D("alpha", "dimensionless", "fine-structure constant (low-energy limit)",
   value=0.0072973525643, uncertainty=1.1e-12,
   source="CODATA 2022 (data/codata-2022/allascii.txt)",
   notes="scale dependent; this is the Thomson limit value", tags=("target",))
_D("mu_pe", "dimensionless", "proton-to-electron mass ratio m_p/m_e",
   value=1836.152673426, uncertainty=3.2e-08,
   source="CODATA 2022 (data/codata-2022/allascii.txt)",
   notes="algebraically dependent on m_p and m_e: not independent data",
   tags=("target", "derived"))

# -- generic state / system variables -------------------------------------
_D("M", "mass", "mass of a gravitating body")
_D("m", "mass", "mass of a test body or particle")
_D("r", "length", "radial coordinate or separation")
_D("R", "length", "characteristic radius of a body")
_D("v", "velocity", "speed")
_D("t", "time", "time")
_D("T", "temperature", "thermodynamic temperature")
_D("omega", "angular_frequency", "angular frequency")
_D("nu", "frequency", "frequency")
_D("lambda_", "length", "wavelength")
_D("p", "momentum", "momentum")
_D("E", "energy", "energy", tags=("may_be_negative",))
_D("E_k", "energy", "kinetic energy")
_D("L_ang", "angular_momentum", "angular momentum")
_D("q", "charge", "electric charge", tags=("may_be_negative",))
_D("q1", "charge", "first electric charge", tags=("may_be_negative",))
_D("q2", "charge", "second electric charge", tags=("may_be_negative",))
_D("B", "magnetic_flux_density", "magnetic flux density")
_D("E_field", "electric_field", "electric field magnitude")
_D("rho", "mass_density", "mass density")
_D("rho_crit", "mass_density", "critical density of the universe")
_D("H", Dimension.of(T=-1), "Hubble parameter")
_D("n", "dimensionless", "principal quantum number or generic integer index")
_D("Z", "dimensionless", "atomic number")
_D("A_num", "dimensionless", "mass number")
_D("N_part", "dimensionless", "number of particles")
_D("S_ent", "entropy", "entropy")
_D("A_area", "area", "area")
_D("V_vol", "volume", "volume")
_D("P", "pressure", "pressure")
_D("F", "force", "force")
_D("a", "acceleration", "acceleration")
_D("g", "acceleration", "gravitational field strength")
_D("L_lum", "power", "luminosity")
_D("I_moment", Dimension.of(M=1, L=2), "moment of inertia")
_D("sigma_cross", "area", "cross section")

# -- derived / auxiliary quantities used by the corpus ---------------------
_D("Phi_g", Dimension.of(L=2, T=-2), "gravitational potential per unit mass",
   tags=("may_be_negative",))
_D("dtau_dt", "dimensionless", "proper-time rate of a static observer")
_D("z_red", "dimensionless", "redshift")
_D("gamma", "dimensionless", "Lorentz factor")
_D("beta", "dimensionless", "speed in units of c")
_D("Xi_g", "dimensionless", "gravitational compactness G*M/(r*c^2)",
   notes="known composite parameter; baseline, not a new result")
_D("Omega_m", "dimensionless", "density parameter rho/rho_crit")
_D("theta_def", "dimensionless", "light deflection angle")
_D("U_em", "energy", "electromagnetic potential energy", tags=("may_be_negative",))
_D("Z_imp", Dimension.of(M=1, L=2, T=-3, I=-2), "electrical impedance")
_D("mu_mag", "magnetic_moment", "magnetic moment")
_D("chi_mag", "dimensionless", "magnetic susceptibility")
_D("W_work", "energy", "work")
_D("Period", "time", "period")
_D("n_density", Dimension.of(L=-3), "number density")
_D("u_density", "energy_density", "energy density")
_D("Z_part", "dimensionless", "partition function")
_D("W_states", "dimensionless", "number of accessible microstates")
_D("v_rec", "velocity", "recession velocity")

# -- quantities added with the corpus extension (P5) -----------------------
_D("x", "length", "displacement or coordinate")
_D("l_len", "length", "pendulum length")
_D("L_len", "length", "length of an object or path")
_D("L_contr", "length", "contracted length")
_D("L_box", "length", "width of a confining box")
_D("h_ht", "length", "height")
_D("d_sep", "length", "separation (slits, plates, lattice planes)")
_D("d_img", "length", "image distance")
_D("d_dist", "length", "distance to a source")
_D("f_focal", "length", "focal length")
_D("a_semi", "length", "semi-major axis")
_D("r_0", "length", "nuclear radius constant")
_D("dlambda", "length", "wavelength shift")
_D("Delta_x", "length", "position uncertainty")
_D("Delta_p", "momentum", "momentum uncertainty")
_D("Delta_m", "mass", "mass defect")
_D("m1", "mass", "first mass")
_D("m2", "mass", "second mass")
_D("m_red", "mass", "reduced mass")
_D("k_spr", Dimension.of(M=1, T=-2), "spring constant")
_D("mu_fric", "dimensionless", "friction coefficient")
_D("F_n", "force", "normal force")
_D("J_imp", "momentum", "impulse")
_D("tau_tor", "energy", "torque")
_D("U_pot", "energy", "potential energy", tags=("may_be_negative",))
_D("P_pow", "power", "power")
_D("P_tot", "pressure", "total (stagnation) pressure")
_D("v_ex", "velocity", "exhaust speed")
_D("v_1", "velocity", "first velocity")
_D("v_2", "velocity", "second velocity")
_D("eta_visc", Dimension.of(M=1, L=-1, T=-1), "dynamic viscosity")
_D("Re", "dimensionless", "Reynolds number")
_D("Q_flow", Dimension.of(L=3, T=-1), "volumetric flow rate")
_D("mu_lin", Dimension.of(M=1, L=-1), "linear mass density")
_D("T_tension", "force", "string tension")
_D("I_cur", "current", "electric current")
_D("R_res", Dimension.of(M=1, L=2, T=-3, I=-2), "electrical resistance")
_D("C_cap", Dimension.of(M=-1, L=-2, T=4, I=2), "capacitance")
_D("L_ind", Dimension.of(M=1, L=2, T=-2, I=-2), "inductance")
_D("V_volt", Dimension.of(M=1, L=2, T=-3, I=-1), "electric potential difference")
_D("Phi_B", Dimension.of(M=1, L=2, T=-2, I=-1), "magnetic flux")
_D("sigma_cond", Dimension.of(M=-1, L=-3, T=3, I=2), "electrical conductivity")
_D("n_lin", Dimension.of(L=-1), "turns per unit length")
_D("S_poynt", Dimension.of(M=1, T=-3), "intensity / energy flux")
_D("q_flux", Dimension.of(M=1, T=-3), "heat flux")
_D("F_flux", Dimension.of(M=1, T=-3), "radiative flux at the observer")
_D("kappa_th", Dimension.of(M=1, L=1, T=-3, Theta=-1), "thermal conductivity")
_D("k_wave", Dimension.of(L=-1), "wave number")
_D("n_ref", "dimensionless", "refractive index")
_D("n_ref2", "dimensionless", "second refractive index")
_D("theta_1", "dimensionless", "angle (radians)")
_D("theta_2", "dimensionless", "second angle (radians)")
_D("f_obs", "frequency", "observed frequency")
_D("f_src", "frequency", "source frequency")
_D("Q_heat", "energy", "heat absorbed")
_D("T_h", "temperature", "hot reservoir temperature")
_D("T_c", "temperature", "cold reservoir temperature")
_D("T_eff", "temperature", "effective temperature")
_D("T_0", "temperature", "temperature today")
_D("eta_eff", "dimensionless", "efficiency")
_D("gamma_ad", "dimensionless", "adiabatic index")
_D("p_ratio", "dimensionless", "population ratio")
_D("V_0", "volume", "reference volume")
_D("b_wien", Dimension.of(L=1, Theta=1), "Wien displacement constant")
_D("c_s", "velocity", "sound speed")
_D("tau_life", "time", "lifetime or relaxation time")
_D("t_half", "time", "half-life")
_D("E_width", "energy", "energy width of a state")
_D("phi_work", "energy", "work function")
_D("E_bind", "energy", "binding energy")
_D("a_V", "energy", "volume coefficient of the semi-empirical mass formula")
_D("a_S", "energy", "surface coefficient")
_D("a_C", "energy", "Coulomb coefficient")
_D("a_A", "energy", "asymmetry coefficient")
_D("N_decay", "dimensionless", "number of undecayed nuclei")
_D("N_0", "dimensionless", "initial number of nuclei")
_D("N_nuc", "dimensionless", "number of radioactive nuclei")
_D("A_act", "frequency", "activity")
_D("e_ecc", "dimensionless", "orbital eccentricity")
_D("dphi", "dimensionless", "periapsis advance per orbit (radians)")
_D("a_scale", "dimensionless", "scale factor, normalised to 1 today")
_D("k_curv", "dimensionless", "spatial curvature sign", tags=("may_be_negative",))
_D("rho_0", "mass_density", "mass density today")
_D("u_0", "energy_density", "energy density today")
_D("dt_proper", "time", "proper time interval")
_D("dt_obs", "time", "coordinate time interval")
