"""Theory families: a parent law, one limit, the child it gives.

Hand-written ground truth for testing the limit-parent finder (iterations 58-61).
Each entry: (id, parent, variable, direction, child, note). ``direction`` is
"oo" (variable to infinity) or "0" (to zero from above). Formulas are right-hand
sides in sympy syntax; variable names are shared between parent and child.
"""

from __future__ import annotations

FAMILIES: list[tuple[str, str, str, str, str, str]] = [
    ("sr-momentum", "m*v/sqrt(1 - v**2/c**2)", "c", "oo", "m*v", "special relativity to Newton"),
    ("sr-kinetic", "m*c**2*(1/sqrt(1 - v**2/c**2) - 1)", "c", "oo", "m*v**2/2", "special relativity to Newton"),
    ("sr-velocity-addition", "(u + v)/(1 + u*v/c**2)", "c", "oo", "u + v", "velocity addition to Galilean"),
    ("sr-time-dilation", "t/sqrt(1 - v**2/c**2)", "c", "oo", "t", "time dilation to absolute time"),
    ("sr-length-contraction", "L*sqrt(1 - v**2/c**2)", "c", "oo", "L", "length contraction to rigid length"),
    ("sr-doppler-jackson", "omega*sqrt(1 - v**2/c**2)/(1 + v*cos(theta)/c)", "c", "oo", "omega", "relativistic Doppler to unshifted frequency"),
    ("gr-time-dilation", "t*sqrt(1 - 2*G*M/(c**2*r))", "c", "oo", "t", "Schwarzschild time dilation to flat"),
    ("gr-time-dilation-g", "t*sqrt(1 - 2*G*M/(c**2*r))", "G", "0", "t", "same, weak coupling"),
    ("em-retarded-potential", "q/(4*pi*epsilon*r*(1 - v/c))", "c", "oo", "q/(4*pi*epsilon*r)", "retarded potential to Coulomb"),
    ("planck-rayleigh-jeans", "2*h*nu**3/(c**2*(exp(h*nu/(k*T)) - 1))", "h", "0", "2*nu**2*k*T/c**2", "Planck to Rayleigh-Jeans"),
    # bose-classical (child k*T/(h*nu)) removed: it is an asymptotic form, not a limit (the limit diverges); see iteration 60 report
    ("oscillator-energy", "h*nu*(1/2 + 1/(exp(h*nu/(k*T)) - 1))", "h", "0", "k*T", "quantum oscillator to equipartition"),
    ("compton-classical", "Ek/(1 + Ek*(1 - cos(theta))/(m*c**2))", "c", "oo", "Ek", "Compton to Thomson (no recoil)"),
    ("friedmann-flat", "sqrt(8*pi*G*rho/3 - k*c**2/a**2)", "k", "0", "sqrt(8*pi*G*rho/3)", "Friedmann to flat universe"),
    ("kepler-test-mass", "2*pi*sqrt(a**3/(G*(m1 + m2)))", "m2", "0", "2*pi*sqrt(a**3/(G*m1))", "Kepler's third law with a test mass"),
    ("reduced-mass", "m1*m2/(m1 + m2)", "m2", "oo", "m1", "reduced mass with an infinitely heavy partner"),
    ("energy-momentum-massless", "sqrt(p**2*c**2 + m**2*c**4)", "m", "0", "p*c", "energy-momentum relation to massless"),
    ("damped-oscillator", "sqrt(k/m - b**2/(4*m**2))", "b", "0", "sqrt(k/m)", "damped to undamped frequency"),
    ("vdw-no-attraction", "R*T/(V - b) - a/V**2", "a", "0", "R*T/(V - b)", "van der Waals without attraction"),
    ("vdw-no-volume", "R*T/(V - b) - a/V**2", "b", "0", "R*T/V - a/V**2", "van der Waals without excluded volume"),
    ("ideal-from-no-attraction", "R*T/(V - b)", "b", "0", "R*T/V", "excluded volume to ideal gas"),
    ("lens-thin", "1/(1/d1 + 1/d2)", "d2", "oo", "d1", "two-term focal length with one far object"),
]
