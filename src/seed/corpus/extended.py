"""Extension of the corpus from 50 to about 170 entries (roadmap P5).

Written to widen the *shapes* in the corpus, not to be a textbook: each domain
has a few laws that are dimensional analysis in disguise and a few that are
genuine functions, so determinacy and analogy have something to separate.
Kinds are honest: a definition is marked as one.
"""

from __future__ import annotations

from ._table import build

R = []  # rows, grouped by domain below

# ---- mechanics --------------------------------------------------------------
R += [
    ("mech.hooke", "Hooke's law", "mechanics", "F", "k_spr*x", "approx", "small elastic deformation"),
    ("mech.spring_energy", "elastic energy", "mechanics", "U_pot", "k_spr*x**2/2", "sol", "linear spring"),
    ("mech.sho_frequency", "oscillator angular frequency", "mechanics", "omega", "sqrt(k_spr/m)", "sol",
     "mass on a linear spring, no damping"),
    ("mech.pendulum_period", "simple pendulum period", "mechanics", "Period", "2*pi*sqrt(l_len/g)", "approx",
     "small amplitude, point mass, uniform field"),
    ("mech.gravity_potential_surface", "potential energy near a surface", "mechanics", "U_pot", "m*g*h_ht",
     "approx", "height small against the body's radius"),
    ("mech.work", "work of a constant force", "mechanics", "W_work", "F*x", "def", "force parallel to displacement"),
    ("mech.power", "mechanical power", "mechanics", "P_pow", "F*v", "def", "force parallel to velocity"),
    ("mech.friction", "dry friction", "mechanics", "F", "mu_fric*F_n", "approx", "empirical, sliding surfaces"),
    ("mech.impulse", "impulse of a constant force", "mechanics", "J_imp", "F*t", "def", "constant force"),
    ("mech.centripetal_accel", "centripetal acceleration", "mechanics", "a", "v**2/r", "sol", "uniform circular motion"),
    ("mech.centripetal_force", "centripetal force", "mechanics", "F", "m*v**2/r", "sol", "uniform circular motion"),
    ("mech.torque", "torque", "mechanics", "tau_tor", "r*F", "def", "force perpendicular to the lever arm"),
    ("mech.inertia_point", "moment of inertia of a point mass", "mechanics", "I_moment", "m*r**2", "def",
     "point mass at distance r from the axis"),
    ("mech.inertia_sphere", "moment of inertia of a solid sphere", "mechanics", "I_moment", "2*m*R**2/5", "sol",
     "uniform density, axis through the centre"),
    ("mech.inertia_disc", "moment of inertia of a disc", "mechanics", "I_moment", "m*R**2/2", "sol",
     "uniform thin disc, axis perpendicular through the centre"),
    ("mech.free_fall_speed", "speed after free fall", "mechanics", "v", "sqrt(2*g*h_ht)", "sol",
     "from rest, uniform field, no drag"),
    ("mech.kinematic_distance", "distance under constant acceleration", "mechanics", "x", "a*t**2/2", "sol",
     "from rest, constant acceleration"),
    ("mech.kinematic_speed", "speed under constant acceleration", "mechanics", "v", "a*t", "sol",
     "from rest, constant acceleration"),
    ("mech.stokes_drag", "Stokes drag", "mechanics", "F", "6*pi*eta_visc*R*v", "law",
     "sphere, laminar flow, Reynolds number << 1"),
    ("mech.reduced_mass", "reduced mass", "mechanics", "m_red", "m1*m2/(m1 + m2)", "def", "two-body problem"),
    ("mech.rocket", "rocket equation", "mechanics", "v", "v_ex*log(m1/m2)", "law",
     "no external forces, constant exhaust speed; m1 initial, m2 final mass"),
    ("mech.virial_gravity", "virial theorem for an inverse-square force", "mechanics", "E_k", "-U_pot/2", "law",
     "bound orbit averaged over time"),
]

# ---- fluids -----------------------------------------------------------------
R += [
    ("fluid.hydrostatic", "hydrostatic pressure", "fluids", "P", "rho*g*h_ht", "sol", "incompressible fluid at rest"),
    ("fluid.bernoulli", "Bernoulli's equation", "fluids", "P + rho*v**2/2 + rho*g*h_ht", "P_tot", "law",
     "steady, incompressible, inviscid flow along a streamline"),
    ("fluid.reynolds", "Reynolds number", "fluids", "Re", "rho*v*L_len/eta_visc", "def", "any Newtonian flow"),
    ("fluid.poiseuille", "Poiseuille flow rate", "fluids", "Q_flow", "pi*R**4*P/(8*eta_visc*L_len)", "sol",
     "laminar flow in a circular pipe; P is the pressure drop"),
    ("fluid.sound_speed_gas", "sound speed in an ideal gas", "fluids", "c_s", "sqrt(gamma_ad*P/rho)", "sol",
     "adiabatic small-amplitude waves"),
    ("fluid.archimedes", "buoyant force", "fluids", "F", "rho*V_vol*g", "law", "displaced fluid volume V_vol"),
]

# ---- waves and optics -------------------------------------------------------
R += [
    ("wave.light_dispersion", "light dispersion in vacuum", "waves", "omega", "c*k_wave", "law", "vacuum"),
    ("wave.phase_speed", "phase speed", "waves", "v", "omega/k_wave", "def", "single plane wave"),
    ("wave.snell", "Snell's law", "waves", "n_ref*sin(theta_1)", "n_ref2*sin(theta_2)", "law",
     "interface between isotropic media, geometric optics"),
    ("wave.refractive_speed", "refractive index", "waves", "n_ref", "c/v", "def", "isotropic non-dispersive medium"),
    ("wave.double_slit", "double-slit maxima", "waves", "d_sep*sin(theta_1)", "n*lambda_", "sol",
     "far field, narrow slits; n is the order"),
    ("wave.bragg", "Bragg condition", "waves", "n*lambda_", "2*d_sep*sin(theta_1)", "law",
     "crystal lattice planes spaced d_sep; theta_1 is the glancing angle"),
    ("wave.thin_lens", "thin-lens equation", "waves", "1/f_focal", "1/d_dist + 1/d_img", "approx",
     "paraxial rays, thin lens"),
    ("wave.intensity_spherical", "inverse-square intensity", "waves", "S_poynt", "P_pow/(4*pi*r**2)", "sol",
     "isotropic point source, no absorption"),
    ("wave.doppler_sound", "Doppler shift, moving observer", "waves", "f_obs", "f_src*(1 + v/c_s)", "sol",
     "observer approaching a stationary source, v << c_s not required"),
    ("wave.string_speed", "wave speed on a string", "waves", "v", "sqrt(T_tension/mu_lin)", "sol",
     "small transverse displacements"),
    ("wave.radiation_pressure", "radiation pressure", "waves", "P", "S_poynt/c", "law",
     "normal incidence, perfect absorber"),
    ("wave.photon_momentum", "photon momentum", "waves", "p", "E/c", "law", "massless quantum"),
]

# ---- electromagnetism (extension) ------------------------------------------
R += [
    ("em.ohm", "Ohm's law", "electromagnetism", "V_volt", "I_cur*R_res", "approx", "ohmic conductor"),
    ("em.joule_heating", "Joule heating", "electromagnetism", "P_pow", "I_cur**2*R_res", "sol", "ohmic conductor"),
    ("em.capacitor_charge", "capacitor charge", "electromagnetism", "q", "C_cap*V_volt", "def", "linear capacitor"),
    ("em.capacitor_energy", "capacitor energy", "electromagnetism", "U_em", "C_cap*V_volt**2/2", "sol",
     "linear capacitor"),
    ("em.inductor_energy", "inductor energy", "electromagnetism", "U_em", "L_ind*I_cur**2/2", "sol",
     "linear inductor"),
    ("em.rc_time", "RC time constant", "electromagnetism", "tau_life", "R_res*C_cap", "sol", "series RC circuit"),
    ("em.lc_frequency", "LC resonance", "electromagnetism", "omega", "1/sqrt(L_ind*C_cap)", "sol",
     "ideal LC circuit"),
    ("em.parallel_plate", "parallel-plate capacitance", "electromagnetism", "C_cap", "epsilon_0*A_area/d_sep", "sol",
     "plate size >> separation, vacuum gap"),
    ("em.wire_field", "field of a long straight wire", "electromagnetism", "B", "mu_0*I_cur/(2*pi*r)", "sol",
     "infinite straight wire in vacuum"),
    ("em.solenoid_field", "field inside a solenoid", "electromagnetism", "B", "mu_0*n_lin*I_cur", "sol",
     "long ideal solenoid"),
    ("em.electric_energy_density", "electric energy density", "electromagnetism", "u_density",
     "epsilon_0*E_field**2/2", "law", "vacuum"),
    ("em.magnetic_energy_density", "magnetic energy density", "electromagnetism", "u_density",
     "B**2/(2*mu_0)", "law", "vacuum"),
    ("em.poynting_plane_wave", "intensity of a plane wave", "electromagnetism", "S_poynt",
     "c*epsilon_0*E_field**2", "sol", "instantaneous value, vacuum plane wave"),
    ("em.faraday_uniform", "induced emf, uniform flux change", "electromagnetism", "V_volt", "Phi_B/t", "approx",
     "flux changing at a constant rate over time t"),
    ("em.force_on_wire", "force on a current-carrying wire", "electromagnetism", "F", "B*I_cur*L_len", "law",
     "straight wire perpendicular to a uniform field"),
    ("em.larmor_power", "Larmor radiation power", "electromagnetism", "P_pow",
     "q**2*a**2/(6*pi*epsilon_0*c**3)", "law", "non-relativistic accelerated point charge"),
    ("em.drude_conductivity", "Drude conductivity", "electromagnetism", "sigma_cond", "n_density*e**2*tau_life/m_e",
     "approx", "free-electron gas with relaxation time tau_life"),
    ("em.plasma_frequency", "plasma frequency", "electromagnetism", "omega**2", "n_density*e**2/(epsilon_0*m_e)",
     "sol", "cold, collisionless electron plasma"),
    ("em.debye_length", "Debye length", "electromagnetism", "lambda_**2", "epsilon_0*k_B*T/(n_density*e**2)", "sol",
     "single-species screening, thermal equilibrium"),
    ("em.lorentz_electric", "electric force on a charge", "electromagnetism", "F", "q*E_field", "law",
     "point charge in an electric field"),
    ("em.loop_moment", "magnetic moment of a current loop", "electromagnetism", "mu_mag", "I_cur*A_area", "def",
     "planar loop", ("magnetism",)),
    ("em.gyroradius", "gyroradius", "electromagnetism", "R", "m*v/(q*B)", "sol",
     "non-relativistic, velocity perpendicular to a uniform field", ("magnetism",)),
    ("em.dipole_energy", "dipole energy in a field", "electromagnetism", "E", "mu_mag*B", "approx",
     "magnitude, moment aligned with the field", ("magnetism",)),
    ("em.vacuum_impedance", "impedance of free space", "electromagnetism", "Z_imp", "mu_0*c", "id", "vacuum"),
]

# ---- thermodynamics and statistical mechanics (extension) ---------------------
R += [
    ("thermo.carnot", "Carnot efficiency", "thermodynamics", "eta_eff", "1 - T_c/T_h", "law",
     "reversible engine between two reservoirs"),
    ("thermo.first_law", "first law", "thermodynamics", "E", "Q_heat - W_work", "law", "closed system; E is the change"),
    ("thermo.monatomic_energy", "energy of a monatomic ideal gas", "thermodynamics", "E", "3*N_part*k_B*T/2", "sol",
     "classical ideal gas"),
    ("thermo.rms_speed", "rms molecular speed", "thermodynamics", "v", "sqrt(3*k_B*T/m)", "sol",
     "classical ideal gas in equilibrium"),
    ("thermo.mean_speed", "mean molecular speed", "thermodynamics", "v", "sqrt(8*k_B*T/(pi*m))", "sol",
     "Maxwell-Boltzmann distribution"),
    ("thermo.fourier", "Fourier conduction", "thermodynamics", "q_flux", "kappa_th*T/L_len", "approx",
     "steady one-dimensional conduction; T is the temperature difference"),
    ("thermo.wien", "Wien displacement law", "thermodynamics", "lambda_*T", "b_wien", "law",
     "black-body peak wavelength"),
    ("thermo.clausius_entropy", "entropy change", "thermodynamics", "S_ent", "Q_heat/T", "law",
     "reversible heat exchange at constant temperature"),
    ("thermo.boltzmann_factor", "Boltzmann factor", "thermodynamics", "p_ratio", "exp(-E_k/(k_B*T))", "law",
     "canonical equilibrium, ratio of populations"),
    ("thermo.photon_gas_pressure", "photon gas pressure", "thermodynamics", "P", "u_density/3", "law",
     "isotropic radiation"),
    ("thermo.isothermal_work", "isothermal expansion work", "thermodynamics", "W_work", "N_part*k_B*T*log(V_vol/V_0)",
     "sol", "ideal gas, reversible, constant temperature"),
]

# ---- quantum and atomic (extension) --------------------------------------------
R += [
    ("qm.uncertainty_min", "minimum uncertainty product", "quantum", "Delta_x*Delta_p", "hbar/2", "law",
     "saturated by Gaussian states; in general the product is at least this"),
    ("qm.particle_in_box", "particle in a one-dimensional box", "quantum", "E",
     "n**2*pi**2*hbar**2/(2*m*L_box**2)", "sol", "infinite square well"),
    ("qm.larmor_frequency", "Larmor frequency", "atomic", "omega", "e*B/(2*m_e)", "sol",
     "electron orbital moment in a weak field", ("magnetism",)),
    ("qm.fermi_energy", "Fermi energy", "quantum", "E", "hbar**2*(3*pi**2*n_density)**(2/3)/(2*m_e)", "sol",
     "free non-relativistic fermion gas at zero temperature, spin one half"),
    ("qm.compton_shift", "Compton scattering shift", "quantum", "dlambda", "h*(1 - cos(theta_1))/(m_e*c)", "law",
     "photon scattering on a free electron at rest"),
    ("qm.photoelectric", "photoelectric effect", "quantum", "E_k", "h*nu - phi_work", "law",
     "photon energy above the work function"),
    ("qm.energy_time", "energy width and lifetime", "quantum", "E_width*tau_life", "hbar", "approx",
     "order-of-magnitude relation for an unstable state"),
]

# ---- nuclear ----------------------------------------------------------------
R += [
    ("nuc.decay_law", "radioactive decay", "nuclear", "N_decay", "N_0*exp(-t/tau_life)", "law",
     "independent identical nuclei"),
    ("nuc.half_life", "half-life", "nuclear", "t_half", "tau_life*log(2)", "def", "exponential decay"),
    ("nuc.radius", "nuclear radius", "nuclear", "R", "r_0*A_num**(1/3)", "approx",
     "empirical, medium and heavy nuclei"),
    ("nuc.mass_defect", "binding energy from mass defect", "nuclear", "E_bind", "Delta_m*c**2", "law", "any bound system"),
    ("nuc.semf", "semi-empirical mass formula", "nuclear", "E_bind",
     "a_V*A_num - a_S*A_num**(2/3) - a_C*Z*(Z - 1)/A_num**(1/3) - a_A*(A_num - 2*Z)**2/A_num", "approx",
     "liquid-drop model without the pairing term; medium and heavy nuclei"),
    ("nuc.geometric_cross_section", "geometric cross section", "nuclear", "sigma_cross", "pi*R**2", "approx",
     "hard-sphere scattering, short wavelength"),
    ("nuc.mean_free_path", "mean free path", "nuclear", "lambda_", "1/(n_density*sigma_cross)", "def",
     "uniform scatterers, small cross section"),
    ("nuc.activity", "activity", "nuclear", "A_act", "N_nuc/tau_life", "def", "exponential decay"),
]

# ---- astrophysics -----------------------------------------------------------
R += [
    ("astro.eddington_luminosity", "Eddington luminosity", "astrophysics", "L_lum",
     "4*pi*G*M*m_p*c/sigma_cross", "law", "ionised hydrogen, spherical accretion; sigma_cross is the Thomson cross section"),
    ("astro.stellar_luminosity", "black-body stellar luminosity", "astrophysics", "L_lum",
     "4*pi*R**2*sigma_SB*T_eff**4", "sol", "spherical black-body star"),
    ("astro.flux", "flux at distance d", "astrophysics", "F_flux", "L_lum/(4*pi*d_dist**2)", "sol",
     "isotropic source, no absorption, flat space"),
    ("astro.hill_sphere", "Hill radius", "astrophysics", "R", "a_semi*(m/(3*M))**(1/3)", "approx",
     "small mass m orbiting M, low eccentricity"),
    ("astro.tidal_acceleration", "tidal acceleration", "astrophysics", "a", "2*G*M*R/r**3", "approx",
     "body of radius R at distance r >> R from mass M"),
    ("astro.jeans_length", "Jeans length", "astrophysics", "lambda_", "c_s*sqrt(pi/(G*rho))", "approx",
     "uniform self-gravitating gas, linear perturbations"),
    ("astro.free_fall_time", "free-fall time", "astrophysics", "t", "sqrt(3*pi/(32*G*rho))", "sol",
     "pressureless uniform collapsing sphere"),
    ("astro.vis_viva", "vis-viva equation", "astrophysics", "v**2", "G*M*(2/r - 1/a_semi)", "sol",
     "Keplerian orbit, m << M"),
    ("astro.gr_precession", "periapsis advance per orbit", "astrophysics", "dphi",
     "6*pi*G*M/(a_semi*c**2*(1 - e_ecc**2))", "approx", "weak field, first post-Newtonian order"),
    ("astro.light_deflection", "light deflection by a mass", "astrophysics", "theta_def", "4*G*M/(R*c**2)", "approx",
     "weak field; R is the impact parameter"),
    ("astro.virial_mass", "virial mass", "astrophysics", "M", "5*v**2*R/G", "approx",
     "uniform sphere in virial equilibrium; v is the one-dimensional dispersion"),
    ("astro.isco_radius", "innermost stable circular orbit", "astrophysics", "R", "6*G*M/c**2", "sol",
     "Schwarzschild geometry, non-rotating"),
]

# ---- cosmology (extension) -------------------------------------------------------
R += [
    ("cosmo.friedmann", "Friedmann equation", "cosmology", "H**2", "8*pi*G*rho/3 - k_curv*c**2/R**2 + Lambda*c**2/3",
     "law", "homogeneous isotropic universe; R is the curvature radius, k_curv = -1, 0, +1"),
    ("cosmo.de_sitter", "de Sitter expansion", "cosmology", "H**2", "Lambda*c**2/3", "sol",
     "cosmological constant dominated"),
    ("cosmo.redshift_scale", "redshift and scale factor", "cosmology", "1 + z_red", "1/a_scale", "def",
     "a_scale normalised to 1 today"),
    ("cosmo.cmb_scaling", "radiation temperature scaling", "cosmology", "T", "T_0*(1 + z_red)", "law",
     "adiabatic expansion of a black-body radiation field"),
    ("cosmo.hubble_time", "Hubble time", "cosmology", "t", "1/H", "def", "order-of-magnitude age scale"),
    ("cosmo.lambda_density", "vacuum energy density equivalent", "cosmology", "Lambda", "8*pi*G*rho/c**2", "id",
     "rho is the mass density of the vacuum energy"),
    ("cosmo.low_z_distance", "low-redshift distance", "cosmology", "d_dist", "c*z_red/H", "approx",
     "z << 1"),
    ("cosmo.matter_scaling", "dilution of matter", "cosmology", "rho", "rho_0/a_scale**3", "law",
     "non-relativistic matter, no creation"),
    ("cosmo.radiation_scaling", "dilution of radiation", "cosmology", "u_density", "u_0/a_scale**4", "law",
     "free radiation"),
]

# ---- special relativity (extension) -----------------------------------------------
R += [
    ("rel.time_dilation", "time dilation", "relativity", "dt_obs", "dt_proper/sqrt(1 - v**2/c**2)", "law",
     "inertial frames"),
    ("rel.length_contraction", "length contraction", "relativity", "L_contr", "L_len*sqrt(1 - v**2/c**2)", "law",
     "length along the motion, inertial frames"),
    ("rel.doppler_recession", "relativistic Doppler shift", "relativity", "f_obs",
     "f_src*sqrt((1 - v/c)/(1 + v/c))", "law", "source receding along the line of sight"),
    ("rel.velocity_addition", "velocity addition", "relativity", "v", "(v_1 + v_2)/(1 + v_1*v_2/c**2)", "law",
     "collinear velocities"),
    ("rel.kinetic_energy", "relativistic kinetic energy", "relativity", "E_k",
     "m*c**2*(1/sqrt(1 - v**2/c**2) - 1)", "law", "free massive particle"),
]

EQUATIONS = build(R)
