"""The 100 equations of the Feynman symbolic-regression set (Udrescu and Tegmark),
with dimensions assigned per equation and a homogeneity checker.

The equations come from ``data/feynman/FeynmanEquations.csv`` (frozen copy).
The tarball with the original units was not reachable, so the dimension of every
variable is assigned here from the formula and checked for homogeneity; the
assignments are the analyst's, the equations and their selection are not.
"""

from __future__ import annotations

import csv
import re
from fractions import Fraction
from pathlib import Path

import sympy as sp

BASES = ("M", "L", "T", "I", "Th", "N")
DATA = Path(__file__).resolve().parents[2] / "data" / "feynman" / "FeynmanEquations.csv"

# Named dimensions: exponent strings over M L T I Th N, e.g. "M1 L2 T-2".
_W = {
    "1": "", "len": "L1", "area": "L2", "vol": "L3", "mass": "M1", "time": "T1", "freq": "T-1",
    "vel": "L1 T-1", "acc": "L1 T-2", "force": "M1 L1 T-2", "energy": "M1 L2 T-2",
    "mom": "M1 L1 T-1", "angmom": "M1 L2 T-1", "power": "M1 L2 T-3", "charge": "T1 I1",
    "eps": "M-1 L-3 T4 I2", "E": "M1 L1 T-3 I-1", "B": "M1 T-2 I-1", "pot": "M1 L2 T-3 I-1",
    "G": "M-1 L3 T-2", "h": "M1 L2 T-1", "kb": "M1 L2 T-2 Th-1", "temp": "Th1",
    "press": "M1 L-1 T-2", "cap": "M-1 L-2 T4 I2", "dip": "T1 I1 L1", "magmom": "I1 L2",
    "curr": "I1", "kspring": "M1 T-2", "wavenum": "L-1", "flux": "M1 T-3", "edens": "M1 L-1 T-2",
    "mobility": "M-1 T1", "diff": "L2 T-1", "kappa": "M1 L1 T-3 Th-1", "rho": "M1 L-3",
    "ndens": "L-3", "chdens": "T1 I1 L-3", "surfch": "T1 I1 L-2", "pol": "T1 I1 L-2",
    "magn": "I1 L-1", "jdens": "I1 L-2", "vecpot": "M1 L1 T-2 I-1", "radiance": "M1 T-2",
    "alphavol": "L3",
    "qG": "M1/2 L3/2 T-1", "EG": "M1/2 L-1/2 T-1", "potG": "M1/2 L1/2 T-1", "kG": "M1 L3 T-2",
}


def dim(spec: str) -> tuple[Fraction, ...]:
    exps = dict.fromkeys(BASES, Fraction(0))
    for token in _W[spec].split():
        m = re.fullmatch(r"([A-Za-z]+)(-?[0-9]+(?:/[0-9]+)?)", token)
        exps[m.group(1)] = Fraction(m.group(2))
    return tuple(exps[b] for b in BASES)


# Per equation: variable (and the output) to a named dimension. "1" is dimensionless.
# Where the source leaves a quantity free (Gaussian and inner-product equations), it is
# taken dimensionless: an assumption, flagged in ``FREE``.
_L, _V = "len", "vel"
ASSIGN: dict[str, dict[str, str]] = {
    "I.6.2a": {"f": "1", "theta": "1"}, "I.6.2": {"f": "1", "theta": "1", "sigma": "1"},
    "I.6.2b": {"f": "1", "theta": "1", "theta1": "1", "sigma": "1"},
    "I.8.14": {"d": _L, "x1": _L, "x2": _L, "y1": _L, "y2": _L},
    "I.9.18": {"F": "force", "G": "G", "m1": "mass", "m2": "mass", "x1": _L, "x2": _L, "y1": _L, "y2": _L, "z1": _L, "z2": _L},
    "I.10.7": {"m": "mass", "m_0": "mass", "v": _V, "c": _V},
    "I.11.19": {"A": "1", "x1": "1", "x2": "1", "x3": "1", "y1": "1", "y2": "1", "y3": "1"},
    "I.12.1": {"F": "force", "mu": "1", "Nn": "force"},
    "I.12.2": {"F": "force", "q1": "charge", "q2": "charge", "epsilon": "eps", "r": _L},
    "I.12.4": {"Ef": "E", "q1": "charge", "epsilon": "eps", "r": _L},
    "I.12.5": {"F": "force", "q2": "charge", "Ef": "E"},
    "I.12.11": {"F": "force", "q": "charge", "Ef": "E", "B": "B", "v": _V, "theta": "1"},
    "I.13.4": {"K": "energy", "m": "mass", "v": _V, "u": _V, "w": _V},
    "I.13.12": {"U": "energy", "G": "G", "m1": "mass", "m2": "mass", "r1": _L, "r2": _L},
    "I.14.3": {"U": "energy", "m": "mass", "g": "acc", "z": _L},
    "I.14.4": {"U": "energy", "k_spring": "kspring", "x": _L},
    "I.15.3x": {"x1": _L, "x": _L, "u": _V, "c": _V, "t": "time"},
    "I.15.3t": {"t1": "time", "t": "time", "x": _L, "u": _V, "c": _V},
    "I.15.1": {"p": "mom", "m_0": "mass", "v": _V, "c": _V},
    "I.16.6": {"v1": _V, "u": _V, "v": _V, "c": _V},
    "I.18.4": {"r": _L, "r1": _L, "r2": _L, "m1": "mass", "m2": "mass"},
    "I.18.12": {"tau": "energy", "r": _L, "F": "force", "theta": "1"},
    "I.18.14": {"L": "angmom", "m": "mass", "r": _L, "v": _V, "theta": "1"},
    "I.24.6": {"E_n": "energy", "m": "mass", "omega": "freq", "omega_0": "freq", "x": _L},
    "I.25.13": {"Volt": "pot", "q": "charge", "C": "cap"},
    "I.26.2": {"theta1": "1", "theta2": "1", "n": "1"},
    "I.27.6": {"foc": _L, "d1": _L, "d2": _L, "n": "1"},
    "I.29.4": {"k": "wavenum", "omega": "freq", "c": _V},
    "I.29.16": {"x": _L, "x1": _L, "x2": _L, "theta1": "1", "theta2": "1"},
    "I.30.3": {"Int": "1", "Int_0": "1", "theta": "1", "n": "1"},
    "I.30.5": {"theta": "1", "lambd": _L, "d": _L, "n": "1"},
    "I.32.5": {"Pwr": "power", "q": "charge", "a": "acc", "epsilon": "eps", "c": _V},
    "I.32.17": {"Pwr": "power", "epsilon": "eps", "c": _V, "Ef": "E", "r": _L, "omega": "freq", "omega_0": "freq"},
    "I.34.8": {"omega": "freq", "q": "charge", "v": _V, "B": "B", "p": "mom"},
    "I.34.1": {"omega": "freq", "omega_0": "freq", "v": _V, "c": _V},
    "I.34.14": {"omega": "freq", "omega_0": "freq", "v": _V, "c": _V},
    "I.34.27": {"E_n": "energy", "h": "h", "omega": "freq"},
    "I.37.4": {"Int": "1", "I1": "1", "I2": "1", "delta": "1"},
    "I.38.12": {"r": _L, "epsilon": "eps", "h": "h", "m": "mass", "q": "charge"},
    "I.39.1": {"E_n": "energy", "pr": "press", "V": "vol"},
    "I.39.11": {"E_n": "energy", "gamma": "1", "pr": "press", "V": "vol"},
    "I.39.22": {"pr": "press", "n": "1", "kb": "kb", "T": "temp", "V": "vol"},
    "I.40.1": {"n": "ndens", "n_0": "ndens", "m": "mass", "g": "acc", "x": _L, "kb": "kb", "T": "temp"},
    "I.41.16": {"L_rad": "radiance", "omega": "freq", "T": "temp", "h": "h", "kb": "kb", "c": _V},
    "I.43.16": {"v": _V, "mu_drift": "mobility", "q": "charge", "Volt": "pot", "d": _L},
    "I.43.31": {"D": "diff", "mob": "mobility", "kb": "kb", "T": "temp"},
    "I.43.43": {"kappa": "kappa", "gamma": "1", "kb": "kb", "v": _V, "A": "area"},
    "I.44.4": {"E_n": "energy", "n": "1", "kb": "kb", "T": "temp", "V1": "vol", "V2": "vol"},
    "I.47.23": {"c": _V, "gamma": "1", "pr": "press", "rho": "rho"},
    "I.48.2": {"E_n": "energy", "m": "mass", "c": _V, "v": _V},
    "I.50.26": {"x": _L, "x1": _L, "omega": "freq", "t": "time", "alpha": "1"},
    "II.2.42": {"Pwr": "power", "kappa": "kappa", "T1": "temp", "T2": "temp", "A": "area", "d": _L},
    "II.3.24": {"flux": "flux", "Pwr": "power", "r": _L},
    "II.4.23": {"Volt": "pot", "q": "charge", "epsilon": "eps", "r": _L},
    "II.6.11": {"Volt": "pot", "epsilon": "eps", "p_d": "dip", "theta": "1", "r": _L},
    "II.6.15a": {"Ef": "E", "p_d": "dip", "epsilon": "eps", "r": _L, "x": _L, "y": _L, "z": _L},
    "II.6.15b": {"Ef": "E", "p_d": "dip", "epsilon": "eps", "theta": "1", "r": _L},
    "II.8.7": {"E_n": "energy", "q": "charge", "epsilon": "eps", "d": _L},
    "II.8.31": {"E_den": "edens", "epsilon": "eps", "Ef": "E"},
    "II.10.9": {"Ef": "E", "sigma_den": "surfch", "epsilon": "eps", "chi": "1"},
    "II.11.3": {"x": _L, "q": "charge", "Ef": "E", "m": "mass", "omega_0": "freq", "omega": "freq"},
    "II.11.17": {"n": "1", "n_0": "1", "kb": "kb", "T": "temp", "theta": "1", "p_d": "dip", "Ef": "E"},
    "II.11.20": {"Pol": "pol", "n_rho": "ndens", "p_d": "dip", "Ef": "E", "kb": "kb", "T": "temp"},
    "II.11.27": {"Pol": "pol", "n": "ndens", "alpha": "alphavol", "epsilon": "eps", "Ef": "E"},
    "II.11.28": {"theta": "1", "n": "ndens", "alpha": "alphavol"},
    "II.13.17": {"B": "B", "epsilon": "eps", "c": _V, "I": "curr", "r": _L},
    "II.13.23": {"rho_c": "chdens", "rho_c_0": "chdens", "v": _V, "c": _V},
    "II.13.34": {"j": "jdens", "rho_c_0": "chdens", "v": _V, "c": _V},
    "II.15.4": {"E_n": "energy", "mom": "magmom", "B": "B", "theta": "1"},
    "II.15.5": {"E_n": "energy", "p_d": "dip", "Ef": "E", "theta": "1"},
    "II.21.32": {"Volt": "pot", "q": "charge", "epsilon": "eps", "r": _L, "v": _V, "c": _V},
    "II.24.17": {"k": "wavenum", "omega": "freq", "c": _V, "d": _L},
    "II.27.16": {"flux": "flux", "epsilon": "eps", "c": _V, "Ef": "E"},
    "II.27.18": {"E_den": "edens", "epsilon": "eps", "Ef": "E"},
    "II.34.2a": {"I": "curr", "q": "charge", "v": _V, "r": _L},
    "II.34.2": {"mom": "magmom", "q": "charge", "v": _V, "r": _L},
    "II.34.11": {"omega": "freq", "g_": "1", "q": "charge", "B": "B", "m": "mass"},
    "II.34.29a": {"mom": "magmom", "q": "charge", "h": "h", "m": "mass"},
    "II.34.29b": {"E_n": "energy", "g_": "1", "h": "h", "Jz": "angmom", "mom": "magmom", "B": "B"},
    "II.35.18": {"n": "1", "n_0": "1", "kb": "kb", "T": "temp", "mom": "magmom", "B": "B"},
    "II.35.21": {"M": "magn", "n_rho": "ndens", "mom": "magmom", "B": "B", "kb": "kb", "T": "temp"},
    "II.36.38": {"f": "1", "mom": "magmom", "H": "B", "kb": "kb", "T": "temp", "alpha": "1", "epsilon": "eps", "c": _V, "M": "magn"},
    "II.37.1": {"E_n": "energy", "mom": "magmom", "B": "B", "chi": "1"},
    "II.38.3": {"F": "force", "Y": "press", "A": "area", "d": _L, "x": _L},
    "II.38.14": {"mu_S": "press", "Y": "press", "sigma": "1"},
    "III.4.32": {"n": "1", "h": "h", "omega": "freq", "kb": "kb", "T": "temp"},
    "III.4.33": {"E_n": "energy", "h": "h", "omega": "freq", "kb": "kb", "T": "temp"},
    "III.7.38": {"omega": "freq", "mom": "magmom", "B": "B", "h": "h"},
    "III.8.54": {"prob": "1", "E_n": "energy", "t": "time", "h": "h"},
    "III.9.52": {"prob": "1", "p_d": "dip", "Ef": "E", "t": "time", "h": "h", "omega": "freq", "omega_0": "freq"},
    "III.10.19": {"E_n": "energy", "mom": "magmom", "Bx": "B", "By": "B", "Bz": "B"},
    "III.12.43": {"L": "angmom", "n": "1", "h": "h"},
    "III.13.18": {"v": _V, "E_n": "energy", "d": _L, "k": "wavenum", "h": "h"},
    "III.14.14": {"I": "curr", "I_0": "curr", "q": "charge", "Volt": "pot", "kb": "kb", "T": "temp"},
    "III.15.12": {"E_n": "energy", "U": "energy", "k": "wavenum", "d": _L},
    "III.15.14": {"m": "mass", "h": "h", "E_n": "energy", "d": _L},
    "III.15.27": {"k": "wavenum", "alpha": "1", "n": "1", "d": _L},
    "III.17.37": {"f": "1", "beta": "1", "alpha": "1", "theta": "1"},
    "III.19.51": {"E_n": "energy", "m": "mass", "q": "charge", "h": "h", "n": "1", "epsilon": "eps"},
    "III.21.20": {"j": "jdens", "rho_c_0": "chdens", "q": "charge", "A_vec": "vecpot", "m": "mass"},
}
#: equations where a quantity was left dimensionless because the source does not fix it
FREE = ("I.6.2a", "I.6.2", "I.6.2b", "I.11.19", "I.30.3", "I.37.4")

_NS = {"exp": sp.exp, "sqrt": sp.sqrt, "pi": sp.pi, "sin": sp.sin, "cos": sp.cos,
       "arcsin": sp.asin, "ln": sp.log, "tanh": sp.tanh}


def load() -> list[dict]:
    with DATA.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out = []
    for r in rows:
        names = [r[f"v{i}_name"] for i in range(1, 11) if r.get(f"v{i}_name")]
        local = {n: sp.Symbol(n, positive=True) for n in names + [r["Output"]]}
        out.append({"id": r["Filename"], "output": r["Output"], "variables": names,
                    "formula": r["Formula"], "expr": sp.sympify(r["Formula"], locals={**_NS, **local})})
    return out


class DimError(ValueError):
    pass


_ZERO = tuple(Fraction(0) for _ in BASES)


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def _scale(a, k):
    return tuple(x * k for x in a)


def dim_of(expr, table: dict[str, tuple[Fraction, ...]]):
    """Dimension of ``expr``; raises ``DimError`` on an inhomogeneity."""
    if isinstance(expr, sp.Symbol):
        return table[expr.name]
    if expr.is_number:
        return _ZERO
    if isinstance(expr, sp.Add):
        ds = [dim_of(a, table) for a in expr.args]
        if any(d != ds[0] for d in ds):
            raise DimError(f"unequal summands in {expr}")
        return ds[0]
    if isinstance(expr, sp.Mul):
        total = _ZERO
        for a in expr.args:
            total = _add(total, dim_of(a, table))
        return total
    if isinstance(expr, sp.Pow):
        base, power = expr.args
        if dim_of(power, table) != _ZERO:
            raise DimError(f"dimensional exponent in {expr}")
        if not power.is_Rational:
            if dim_of(base, table) != _ZERO:
                raise DimError(f"non-rational power of a dimensional base in {expr}")
            return _ZERO
        return _scale(dim_of(base, table), Fraction(int(power.p), int(power.q)))
    if isinstance(expr, sp.Function):
        if any(dim_of(a, table) != _ZERO for a in expr.args):
            raise DimError(f"dimensional argument in {expr}")
        return _ZERO
    raise DimError(f"cannot handle {expr!r}")


def check(eq: dict) -> tuple[bool, str]:
    spec = ASSIGN.get(eq["id"])
    if spec is None:
        return False, "no assignment"
    names = set(eq["variables"]) | {eq["output"]}
    if set(spec) != names:
        return False, f"assignment keys differ: missing {sorted(names - set(spec))}, extra {sorted(set(spec) - names)}"
    table = {n: dim(w) for n, w in spec.items()}
    try:
        rhs = dim_of(eq["expr"], table)
    except DimError as exc:
        return False, str(exc)
    except KeyError as exc:
        return False, f"unknown symbol {exc}"
    if rhs != table[eq["output"]]:
        return False, f"lhs {table[eq['output']]} != rhs {rhs}"
    return True, "ok"


# The 20 "bonus" equations (Udrescu and Tegmark 2020, Table VI), transcribed from the arXiv version.
# (id, output, formula, {variable: word}); Jackson's equations are in Gaussian units.
BONUS = [
    ("B.Rutherford", "A", "(Z1*Z2*alpha*hbar*c/(4*E*sin(theta/2)**2))**2", {"A": "area", "Z1": "1", "Z2": "1", "alpha": "1", "hbar": "h", "c": "vel", "E": "energy", "theta": "1"}),
    ("B.Friedman", "H", "sqrt(8*pi*G/3*rho - k_f*c**2/a_f**2)", {"H": "freq", "G": "G", "rho": "rho", "k_f": "1", "c": "vel", "a_f": "len"}),
    ("B.Compton", "U", "E/(1+E/(m*c**2)*(1-cos(theta)))", {"U": "energy", "E": "energy", "m": "mass", "c": "vel", "theta": "1"}),
    ("B.GWpower", "P", "-32/5*G**4/c**5*(m1*m2)**2*(m1+m2)/r**5", {"P": "power", "G": "G", "c": "vel", "m1": "mass", "m2": "mass", "r": "len"}),
    ("B.aberration", "theta1", "acos((cos(theta2)-v/c)/(1-v/c*cos(theta2)))", {"theta1": "1", "theta2": "1", "v": "vel", "c": "vel"}),
    ("B.Nslit", "I", "I_0*(sin(alpha/2)/(alpha/2)*sin(N*delta/2)/sin(delta/2))**2", {"I": "1", "I_0": "1", "alpha": "1", "N": "1", "delta": "1"}),
    ("B.Goldstein3.16", "v", "sqrt(2/m*(E-U-L**2/(2*m*r**2)))", {"v": "vel", "m": "mass", "E": "energy", "U": "energy", "L": "angmom", "r": "len"}),
    ("B.Goldstein3.55", "k", "m*k_G/L**2*(1+sqrt(1+2*E*L**2/(m*k_G**2))*cos(theta1-theta2))", {"k": "wavenum", "m": "mass", "k_G": "kG", "L": "angmom", "E": "energy", "theta1": "1", "theta2": "1"}),
    ("B.Goldstein3.64", "r", "d*(1-alpha**2)/(1+alpha*cos(theta1-theta2))", {"r": "len", "d": "len", "alpha": "1", "theta1": "1", "theta2": "1"}),
    ("B.Goldstein3.74", "t", "2*pi*d**(sp.Rational(3, 2))/sqrt(G*(m1+m2))", {"t": "time", "d": "len", "G": "G", "m1": "mass", "m2": "mass"}),
    ("B.Goldstein3.99", "alpha", "sqrt(1+2*epsilon**2*E*L**2/(m*(Z1*Z2*q**2)**2))", {"alpha": "1", "epsilon": "1", "E": "energy", "L": "angmom", "m": "mass", "Z1": "1", "Z2": "1", "q": "qG"}),
    ("B.Goldstein8.56", "E", "sqrt((p-q*A_vec)**2*c**2+m**2*c**4)+q*V_e", {"E": "energy", "p": "mom", "q": "charge", "A_vec": "vecpot", "c": "vel", "m": "mass", "V_e": "pot"}),
    ("B.Goldstein12.80", "E", "1/(2*m)*(p**2+m**2*omega**2*x**2*(1+alpha*x/y))", {"E": "energy", "m": "mass", "p": "mom", "omega": "freq", "x": "len", "alpha": "1", "y": "len"}),
    ("B.Jackson2.11", "F", "q/(4*pi*epsilon*y**2)*(4*pi*epsilon*V_e*d-q*d*y**3/(y**2-d**2)**2)", {"F": "force", "q": "charge", "epsilon": "eps", "y": "len", "V_e": "pot", "d": "len"}),
    ("B.Jackson3.45", "V_e", "q/sqrt(r**2+d**2-2*d*r*cos(alpha))", {"V_e": "potG", "q": "qG", "r": "len", "d": "len", "alpha": "1"}),
    ("B.Jackson4.60", "V_e", "E_f*cos(theta)*((alpha-1)/(alpha+2)*d**3/r**2-r)", {"V_e": "potG", "E_f": "EG", "theta": "1", "alpha": "1", "d": "len", "r": "len"}),
    ("B.Jackson11.38", "omega_0", "sqrt(1-v**2/c**2)/(1+v/c*cos(theta))*omega", {"omega_0": "freq", "v": "vel", "c": "vel", "theta": "1", "omega": "freq"}),
    ("B.Weinberg15.2.1", "rho", "3/(8*pi*G)*(c**2*k_f/a_f**2+H**2)", {"rho": "rho", "G": "G", "c": "vel", "k_f": "1", "a_f": "len", "H": "freq"}),
    ("B.Weinberg15.2.2", "p_f", "-1/(8*pi*G)*(c**4*k_f/a_f**2+c**2*H**2*(1-2*alpha))", {"p_f": "press", "G": "G", "c": "vel", "k_f": "1", "a_f": "len", "H": "freq", "alpha": "1"}),
    ("B.KleinNishina", "A", "pi*alpha**2*hbar**2/(m**2*c**2)*(omega_0/omega)**2*(omega_0/omega+omega/omega_0-sin(theta)**2)", {"A": "area", "alpha": "1", "hbar": "h", "m": "mass", "c": "vel", "omega_0": "freq", "omega": "freq", "theta": "1"}),
]


def load_bonus() -> list[dict]:
    out = []
    ns = dict(_NS, acos=sp.acos, sp=sp)
    for eid, output, formula, assign in BONUS:
        ASSIGN[eid] = assign
        local = {n: sp.Symbol(n, positive=True) for n in assign}
        variables = [n for n in assign if n != output]
        out.append({"id": eid, "output": output, "variables": variables, "formula": formula,
                    "expr": sp.sympify(formula, locals={**ns, **local})})
    return out
