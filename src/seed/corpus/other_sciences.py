"""Small corpora from chemistry, biology and economics (iteration 1, F4).

Purpose: a *null* for the analogy result. If laws from these fields fall into
the same few form classes as physics, form sharing is a property of closed-form
science in general, not evidence about physics.

Conventions, because the SI base set was reused: currency is carried on the
spare luminous-intensity slot ``J`` (a stand-in, nothing to do with light);
populations and counts are dimensionless; amounts of substance use ``N``.
The registry is separate from the physics registry.
"""

from __future__ import annotations

from fractions import Fraction

from ..dimensions import Dimension as D
from ..equations import Corpus
from ..symbols import Registry
from ._table import build

OTHER = Registry()
_ = OTHER.define
DL = "dimensionless"
_DIMS = {
    DL: D.dimensionless(),
}

def _s(name, dim, desc, **kw):
    OTHER.define(name, dim if isinstance(dim, D) else _DIMS[dim], desc, **kw)

T_ = D.of(T=1)
# ---- chemistry ---------------------------------------------------------
_s("conc", D.of(N=1, L=-3), "concentration")
_s("conc_0", D.of(N=1, L=-3), "initial concentration")
_s("conc_1", D.of(N=1, L=-3), "concentration, side 1")
_s("conc_2", D.of(N=1, L=-3), "concentration, side 2")
_s("S_sub", D.of(N=1, L=-3), "substrate concentration")
_s("K_m", D.of(N=1, L=-3), "Michaelis constant")
_s("V_max", D.of(N=1, L=-3, T=-1), "maximal rate")
_s("v_rate", D.of(N=1, L=-3, T=-1), "reaction rate")
_s("k_1", D.of(T=-1), "first-order rate constant")
_s("k_2", D.of(L=3, N=-1, T=-1), "second-order rate constant")
_s("t", T_, "time")
_s("A_pre", D.of(T=-1), "Arrhenius prefactor")
_s("E_a", D.of(M=1, L=2, T=-2, N=-1), "molar activation energy")
_s("dG_act", D.of(M=1, L=2, T=-2, N=-1), "molar activation free energy")
_s("R_gas", D.of(M=1, L=2, T=-2, N=-1, Theta=-1), "molar gas constant")
_s("k_B", D.of(M=1, L=2, T=-2, Theta=-1), "Boltzmann constant")
_s("h", D.of(M=1, L=2, T=-1), "Planck constant")
_s("F_far", D.of(I=1, T=1, N=-1), "Faraday constant")
_s("T", D.of(Theta=1), "temperature")
_s("P", D.of(M=1, L=-1, T=-2), "pressure")
_s("Pi_osm", D.of(M=1, L=-1, T=-2), "osmotic pressure")
_s("eps_abs", D.of(L=2, N=-1), "molar absorptivity")
_s("l_path", D.of(L=1), "optical path length")
_s("A_abs", DL, "absorbance")
_s("z_ion", DL, "ion charge number")
_s("V_nernst", D.of(M=1, L=2, T=-3, I=-1), "Nernst potential")
_s("J_flux", D.of(N=1, L=-2, T=-1), "diffusive flux")
_s("D_diff", D.of(L=2, T=-1), "diffusion coefficient")
_s("x_len", D.of(L=1), "distance")
_s("eta_visc", D.of(M=1, L=-1, T=-1), "viscosity")
_s("r_rad", D.of(L=1), "particle radius")
_s("theta_cov", DL, "surface coverage")
_s("K_ads", D.of(M=-1, L=1, T=2), "adsorption constant")
_s("K_eq", DL, "equilibrium constant")
_s("k_eyr", D.of(T=-1), "Eyring rate constant")

CHEM = [
    ("chem.first_order", "first-order decay", "chemistry", "conc", "conc_0*exp(-k_1*t)", "sol", "single reactant, irreversible"),
    ("chem.second_order", "second-order kinetics", "chemistry", "1/conc", "1/conc_0 + k_2*t", "sol", "2A -> products, equal concentrations"),
    ("chem.arrhenius", "Arrhenius law", "chemistry", "k_1", "A_pre*exp(-E_a/(R_gas*T))", "law", "elementary reaction, moderate temperature range"),
    ("chem.michaelis_menten", "Michaelis-Menten kinetics", "chemistry", "v_rate", "V_max*S_sub/(K_m + S_sub)", "law", "single substrate, quasi-steady state"),
    ("chem.beer_lambert", "Beer-Lambert law", "chemistry", "A_abs", "eps_abs*conc*l_path", "law", "dilute solution, monochromatic light"),
    ("chem.nernst", "Nernst equation", "chemistry", "V_nernst", "R_gas*T*log(conc_1/conc_2)/(z_ion*F_far)", "law", "equilibrium across a membrane"),
    ("chem.fick", "Fick's first law", "chemistry", "J_flux", "D_diff*conc/x_len", "approx", "uniform gradient, dilute"),
    ("chem.stokes_einstein", "Stokes-Einstein relation", "chemistry", "D_diff", "k_B*T/(6*pi*eta_visc*r_rad)", "law", "spherical particle in a continuum fluid"),
    ("chem.langmuir", "Langmuir isotherm", "chemistry", "theta_cov", "K_ads*P/(1 + K_ads*P)", "law", "monolayer, independent sites"),
    ("chem.van_t_hoff", "van 't Hoff osmotic pressure", "chemistry", "Pi_osm", "conc*R_gas*T", "approx", "dilute ideal solution"),
    ("chem.eyring", "Eyring equation", "chemistry", "k_eyr", "k_B*T*exp(-dG_act/(R_gas*T))/h", "law", "transition-state theory"),
    ("chem.mass_action", "equilibrium constant", "chemistry", "K_eq", "exp(-dG_act/(R_gas*T))", "law", "ideal mixture; dG_act is the reaction free energy"),
    ("chem.diffusion_time", "diffusion time", "chemistry", "t", "x_len**2/(2*D_diff)", "approx", "one-dimensional random walk"),
]

# ---- biology -----------------------------------------------------------
_s("N_pop", DL, "population size")
_s("N_0pop", DL, "initial population")
_s("K_cap", DL, "carrying capacity")
_s("r_gr", D.of(T=-1), "growth rate")
_s("y_hill", DL, "fractional response")
_s("x_conc", D.of(N=1, L=-3), "ligand concentration")
_s("K_half", D.of(N=1, L=-3), "half-saturation concentration")
_s("B_met", D.of(M=1, L=2, T=-3), "metabolic rate")
_s("M_body", D.of(M=1), "body mass")
_s("a_alloc", D.of(M=Fraction(1, 4), L=2, T=-3), "allometric coefficient")
_s("p_all", DL, "allele frequency p")
_s("q_all", DL, "allele frequency q")
_s("S_stim", DL, "perceived sensation")
_s("I_stim", DL, "stimulus intensity")
_s("I_0stim", DL, "threshold intensity")
_s("beta_inf", D.of(T=-1), "infection rate")
_s("gamma_rec", D.of(T=-1), "recovery rate")
_s("R0", DL, "basic reproduction number")
_s("h_thr", DL, "herd immunity threshold")
_s("mu_mut", DL, "mutation rate")
_s("s_sel", DL, "selection coefficient")
_s("q_eq", DL, "equilibrium allele frequency")
_s("k_w", DL, "sensory constant")

BIO = [
    ("bio.exponential", "exponential growth", "biology", "N_pop", "N_0pop*exp(r_gr*t)", "sol", "unlimited resources"),
    ("bio.logistic", "logistic growth", "biology", "N_pop", "K_cap/(1 + (K_cap - N_0pop)*exp(-r_gr*t)/N_0pop)", "sol", "single population, fixed carrying capacity"),
    ("bio.hill", "Hill equation, coefficient 2", "biology", "y_hill", "x_conc**2/(K_half**2 + x_conc**2)", "law", "cooperative binding"),
    ("bio.kleiber", "Kleiber's law", "biology", "B_met", "a_alloc*M_body**(3/4)", "approx", "across species, empirical"),
    ("bio.hardy_weinberg", "Hardy-Weinberg", "biology", "p_all**2 + 2*p_all*q_all + q_all**2", "(p_all + q_all)**2", "id", "diploid, one locus"),
    ("bio.weber_fechner", "Weber-Fechner law", "biology", "S_stim", "k_w*log(I_stim/I_0stim)", "approx", "mid-range stimulus"),
    ("bio.r0", "basic reproduction number", "biology", "R0", "beta_inf/gamma_rec", "def", "SIR model, well mixed"),
    ("bio.herd", "herd immunity threshold", "biology", "h_thr", "1 - 1/R0", "sol", "homogeneous mixing, perfect vaccine"),
    ("bio.mutation_selection", "mutation-selection balance", "biology", "q_eq", "sqrt(mu_mut/s_sel)", "sol", "recessive deleterious allele"),
]

# ---- economics (J carries currency) ------------------------------------
CUR = D.of(J=1)
_s("A_fv", CUR, "future value, continuous compounding")
_s("P_0", CUR, "principal")
_s("r_int", D.of(T=-1), "continuous interest rate")
_s("FV", CUR, "future value")
_s("PV", CUR, "present value")
_s("r_per", DL, "interest rate per period")
_s("n_per", DL, "number of periods")
_s("P_val", CUR, "asset value")
_s("D_div", CUR, "next dividend")
_s("g_gr", DL, "growth rate per period")
_s("Y_out", D.of(J=1, T=-1), "output")
_s("A_tfp", D.of(J=Fraction(2, 3), T=-1), "total factor productivity")
_s("K_cap_e", CUR, "capital")
_s("L_lab", DL, "labour")
_s("M_money", CUR, "money supply")
_s("V_vel", D.of(T=-1), "velocity of money")
_s("P_price", CUR, "price per unit")
_s("Q_vol", D.of(T=-1), "units traded per time")
_s("t_double", T_, "doubling time")
_s("s_sav", DL, "saving rate")
_s("delta_dep", DL, "depreciation rate")
_s("k_star", DL, "steady-state capital per worker (scaled)")
_s("L_q", DL, "number waiting")
_s("lam_arr", D.of(T=-1), "arrival rate")
_s("W_wait", T_, "waiting time")
_s("f_star", DL, "optimal bet fraction")
_s("p_win", DL, "win probability")
_s("q_loss", DL, "loss probability")
_s("b_odds", DL, "odds")

ECON = [
    ("econ.continuous_interest", "continuous compounding", "economics", "A_fv", "P_0*exp(r_int*t)", "sol", "constant rate"),
    ("econ.present_value", "present value", "economics", "PV", "FV/(1 + r_per)**n_per", "def", "constant rate per period"),
    ("econ.gordon", "Gordon growth model", "economics", "P_val", "D_div/(r_per - g_gr)", "sol", "perpetuity, r > g"),
    ("econ.cobb_douglas", "Cobb-Douglas production", "economics", "Y_out", "A_tfp*K_cap_e**(1/3)*L_lab**(2/3)", "approx", "constant returns, capital share 1/3"),
    ("econ.quantity_theory", "equation of exchange", "economics", "M_money*V_vel", "P_price*Q_vol", "id", "definition of velocity"),
    ("econ.rule_of_72", "doubling time", "economics", "t_double", "log(2)/r_int", "sol", "continuous compounding"),
    ("econ.solow", "Solow steady state", "economics", "k_star", "(s_sav/delta_dep)**(3/2)", "sol", "Cobb-Douglas with capital share 1/3"),
    ("econ.little", "Little's law", "economics", "L_q", "lam_arr*W_wait", "law", "stationary queue"),
    ("econ.kelly", "Kelly criterion", "economics", "f_star", "p_win - q_loss/b_odds", "law", "repeated independent bets"),
]


def build_all() -> dict[str, Corpus]:
    src = "standard textbook result; no reference checked (null corpus, not part of the physics corpus)"
    out = {}
    for name, rows in (("chemistry", CHEM), ("biology", BIO), ("economics", ECON)):
        out[name] = Corpus(build(rows, registry=OTHER, source=src), registry=OTHER)
    return out


def combined() -> Corpus:
    parts = build_all()
    return Corpus([eq for c in parts.values() for eq in c], registry=OTHER)
