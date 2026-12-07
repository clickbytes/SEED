"""QUDT definitions as formulas (iteration 122).

The planted check is gate G1 of docs/iterations/iter-122.md: at least 95% of equations written by the project in the
notation of the QUDT definitions must be recovered as the exact expression. The check was written before the parser
was run on the real list; the cases follow the notation seen in the vocabulary (fractions, subscripts, Greek letters,
Euler's number, logarithms, powers, thin spaces).
"""

import re
from fractions import Fraction

import pytest
import sympy as sp

from seed import qudt

B = chr(92)


def L(s: str) -> str:
    """Write LaTeX with '@' standing for a backslash, so the table below stays readable."""
    return s.replace("@", B)


# (latex, symbols glossed as quantities, expected right-hand side in python syntax, expected left-hand name)
PLANTED = [
    ("n = @frac{N}{V}", (), "N/V", "n"),
    ("I = pv", (), "p*v", "I"),
    ("p = m@upsilon", (), "m*upsilon", "p"),
    ("R = @frac{u}{i}", (), "u/i", "R"),
    ("C_m = @frac{C}{n}", (), "C/n", "Cm"),
    ("T = @frac{1}{f}", (), "1/f", "T"),
    ("E = mc^2", (), "m*c**2", "E"),
    ("P = @frac{1}{2}@rho v^2", (), "rho*v**2/2", "P"),
    ("@lambda_B = e^{@frac{@mu_B}{RT}}", (), "exp(muB/(R*T))", "lambdaB"),
    ("V_b = @alpha@frac{e^2}{4@pi @varepsilon_0 a}", ("e",), "alpha*e**2/(4*pi*varepsilon0*a)", "Vb"),
    ("u = @ln(@frac{E_0}{E})", (), "log(E0/E)", "u"),
    ("w_d = 1 - w_{h2o}", (), "1 - wh2o", "wd"),
    ("x = @sqrt{a^2 + b^2}", (), "sqrt(a**2 + b**2)", "x"),
    ("q = @hbar @omega", (), "hbar*omega", "q"),
    ("F = ma", (), "m*a", "F"),
    ("F = G@frac{m_1 m_2}{r^2}", (), "G*m1*m2/r**2", "F"),
    ("E_k = @frac{1}{2}mv^2", (), "m*v**2/2", "Ek"),
    ("@rho = @frac{m}{V}", (), "m/V", "rho"),
    ("a = @frac{v^2}{r}", (), "v**2/r", "a"),
    ("@omega = 2@pi f", (), "2*pi*f", "omega"),
    ("f = @frac{1}{T}", (), "1/T", "f"),
    ("@lambda = @frac{c}{f}", (), "c/f", "lambda"),
    ("P = @frac{W}{t}", (), "W/t", "P"),
    ("p = @frac{F}{A}", (), "F/A", "p"),
    ("Q = CV", (), "C*V", "Q"),
    ("E = hf", (), "h*f", "E"),
    ("E = h@nu", (), "h*nu", "E"),
    ("g = @frac{GM}{r^2}", (), "G*M/r**2", "g"),
    ("@tau = rF@sin@theta", (), "r*F*sin(theta)", "tau"),
    ("n = @frac{c}{v}", (), "c/v", "n"),
    ("@mu = @frac{m_1 m_2}{m_1 + m_2}", (), "m1*m2/(m1 + m2)", "mu"),
    ("@eta = 1 - @frac{T_c}{T_h}", (), "1 - Tc/Th", "eta"),
    ("S = k@ln W", (), "k*log(W)", "S"),
    ("I = I_0 e^{-@mu x}", (), "I0*exp(-mu*x)", "I"),
    ("E = @frac{F}{q}", (), "F/q", "E"),
    ("K = @frac{1}{2}kx^2", (), "k*x**2/2", "K"),
    ("x = A@cos(@omega t)", (), "A*cos(omega*t)", "x"),
    ("y = x^{-1/2}", (), "x**(-1/2)", "y"),
    ("Z = R + @frac{1}{@omega C}", (), "R + 1/(omega*C)", "Z"),
    ("@alpha = @frac{1}{4@pi @epsilon_0}@frac{e^2}{@hbar c}", ("e",), "e**2/(4*pi*epsilon0*hbar*c)", "alpha"),
    ("H = @frac{B}{@mu_0}", (), "B/mu0", "H"),
    ("x = a@,b", (), "a*b", "x"),
    ("x = @frac{@left(a + b@right)}{c}", (), "(a + b)/c", "x"),
    ("x = a @cdot b", (), "a*b", "x"),
    ("N = N_0 e^{-@lambda t}", (), "N0*exp(-lam*t)", "N"),
    ("A = @pi r^2", (), "pi*r**2", "A"),
    ("V = @frac{4}{3}@pi r^3", (), "4*pi*r**3/3", "V"),
]


def _expected(rhs: str):
    names = set(re.findall(r"[A-Za-z][A-Za-z0-9]*", rhs)) - {"exp", "log", "sqrt", "sin", "cos", "pi"}
    loc = {n: sp.Symbol(n, positive=True) for n in names}
    loc["lam"] = sp.Symbol("lambda", positive=True)          # "lambda" is a python keyword, so the table says "lam"
    return sp.sympify(rhs, locals=loc)


def test_planted_recovery_rate():
    pytest.importorskip("antlr4")
    ok, failures = 0, []
    for tex, glossed, rhs, lhs in PLANTED:
        try:
            res = qudt.parse(L(tex), set(glossed))
            good = res is not None and res[0] == lhs and sp.simplify(res[1] - _expected(rhs)) == 0
        except Exception as exc:                       # a parser error counts as a miss
            good = False
            res = repr(exc)[:60]
        if good:
            ok += 1
        else:
            failures.append((tex, res))
    assert len(PLANTED) >= 40
    assert ok / len(PLANTED) >= 0.95, f"{ok} of {len(PLANTED)} recovered; misses: {failures}"


def test_euler_number_is_not_read_when_e_is_a_quantity():
    assert qudt.euler_to_exp("y = e^{-x}", set()) == "y = " + B + "exp(-x)"
    assert qudt.euler_to_exp("y = e^x", set()) == "y = " + B + "exp(x)"
    assert qudt.euler_to_exp("y = e^2/r", {"e"}) == "y = e^2/r"
    assert qudt.euler_to_exp("y = " + B + "frac{e^{2}}{r}", {"e"}) == "y = " + B + "frac{e^{2}}{r}"
    assert qudt.euler_to_exp("y = a_e^2", set()) == "y = a_e^2"


def test_dimension_vector_conversion():
    vec, why = qudt.dv_tuple("A0E0L1I0M1H0T-2D0")                  # force
    assert why == "ok" and vec == (Fraction(1), Fraction(1), Fraction(-2), Fraction(0), Fraction(0), Fraction(0))
    vec, why = qudt.dv_tuple("A0E0L-0dot5I0M1H0T-2D0")             # a half-integer exponent
    assert vec[1] == Fraction(-1, 2)
    assert qudt.dv_tuple("A0E0L0I1M0H0T0D0") == (None, "luminous")
    assert qudt.dv_tuple("A0E0L0I0M0H0T0D1") == ((Fraction(0),) * 6, "ok")       # a quantity of dimension one
    assert qudt.dv_tuple("A0E0L1I0M0H0T0D1") == (None, "index")


def test_gloss_and_first_equation():
    text = "$W_i = " + B + "frac{E_k}{N_i}$, where $E_k$ is the initial kinetic energy of an ionizing charged particle and $N_i$ is the total ionization."
    assert qudt.first_equation(text) == "W_i = " + B + "frac{E_k}{N_i}"
    pairs = qudt.gloss_pairs(text)
    assert [qudt.symname(s) for s, _ in pairs] == ["Ek", "Ni"]
    assert qudt.first_equation("p = m" + B + "upsilon") == "p = m" + B + "upsilon"
    assert qudt.first_equation("no formula here") is None


def test_phrase_lookup_drops_modifiers_and_refuses_ambiguity():
    index = {"kinetic energy": {"A0E0L2I0M1H0T-2D0"}, "mass": {"M1"}, "pressure": {"p1", "p2"}}
    assert qudt.lookup("the initial kinetic energy of an ionizing charged particle", index) == "A0E0L2I0M1H0T-2D0"
    assert qudt.lookup("pressure", index) is None                   # two different vectors: left unmapped
    assert qudt.lookup("something unknown", index) is None


def test_skip_rules():
    assert qudt.skip_reason("a = " + B + "frac{" + B + "partial x}{y}") is not None
    assert qudt.skip_reason(B + "underline{S} = x") is not None
    assert qudt.skip_reason("a = b") is None
    assert qudt.skip_reason("a = b = c") is not None


def test_vocabulary_files_load():
    kinds = qudt.load_kinds()
    assert len(kinds) > 1000 and sum(1 for k in kinds.values() if k.dv) == len(kinds)
    assert sum(1 for k in kinds.values() if k.latex) >= 376       # triple-quoted definitions are read as well
    consts = qudt.load_constants()
    assert len(consts) > 300
    idx = qudt.label_index(kinds, consts)
    assert "boltzmann constant" in idx and len(idx["boltzmann constant"]) == 1
