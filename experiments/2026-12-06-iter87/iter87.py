from __future__ import annotations
import sympy as sp
from seed import feynman

# dimension vectors over (M, L, T, I, Th, N)
def V(M=0, L=0, T=0, I=0, Th=0, N=0):
    return (M, L, T, I, Th, N)
D = {
    "E": V(1, 1, -3, -1), "eps": V(-1, -3, 4, 2), "mu0": V(1, 1, -2, -2), "r": V(0, 1), "z": V(0, 1), "R": V(0, 1), "d": V(0, 1),
    "a": V(0, 1), "b": V(0, 1), "A": V(0, 2), "q": V(0, 0, 1, 1), "lam": V(0, -1, 1, 1), "sigma": V(0, -2, 1, 1), "I": V(0, 0, 0, 1),
    "B": V(1, 0, -2, -1), "n": V(0, -1), "C": V(-1, -2, 4, 2), "G": V(-1, 3, -2), "M": V(1), "m": V(1), "lam_m": V(1, -1), "sigma_m": V(1, -2),
    "g": V(0, 1, -2), "k": V(1, 0, -2), "Tp": V(0, 0, 1), "a_orb": V(0, 1), "Ten": V(1, 1, -2), "mu_l": V(1, -1), "v": V(0, 1, -1), "L": V(0, 1),
    "Wt": V(1, 2, -2), "w": V(0, 0, -1),
}
SYM = {n: sp.Symbol(n, positive=True) for n in D}
S = lambda s: sp.sympify(s, locals=SYM)
FORMS = {
    "line charge field": ("lam/(2*pi*eps*r)", "E"),
    "plane charge field": ("sigma/(2*eps)", "E"),
    "point charge field": ("q/(4*pi*eps*r**2)", "E"),
    "ring on axis": ("q*z/(4*pi*eps*(z**2 + R**2)**(sp.Rational(3, 2)))".replace("sp.Rational(3, 2)", "3/2"), "E"),
    "disk on axis": ("sigma/(2*eps)*(1 - z/sqrt(z**2 + R**2))", "E"),
    "uniform sphere interior": ("q*r/(4*pi*eps*R**3)", "E"),
    "line current B": ("mu0*I/(2*pi*r)", "B"),
    "solenoid B": ("mu0*n*I", "B"),
    "loop axis B": ("mu0*I*R**2/(2*(z**2 + R**2)**(3/2))", "B"),
    "parallel-plate capacitor": ("eps*A/d", "C"),
    "cylindrical capacitor": ("2*pi*eps*L/log(b/a)", "C"),
    "spherical capacitor": ("4*pi*eps*R", "C"),
    "line mass gravity": ("2*G*lam_m/r", "g"),
    "plane mass gravity": ("2*pi*G*sigma_m", "g"),
    "point mass gravity": ("G*M/r**2", "g"),
    "shell interior": ("G*M*r/R**3", "g"),
    "Gauss sphere area": ("4*pi*r**2", "A"),
    "Gauss cylinder area": ("2*pi*r*L", "A"),
    "spring period": ("2*pi*sqrt(m/k)", "Tp"),
    "Kepler period": ("2*pi*sqrt(a_orb**3/(G*M))", "Tp"),
    "string wave speed": ("sqrt(Ten/mu_l)", "v"),
    "pendulum period": ("2*pi*sqrt(L/g)", "Tp"),
}
OUT = {"E": D["E"], "B": D["B"], "C": D["C"], "g": D["g"], "A": D["A"], "Tp": D["Tp"], "v": D["v"]}

def dim_of(ex):
    return feynman.dim_of(ex, {k: tuple(sp.Rational(x) for x in v) for k, v in D.items()})

bad = []
parsed = {}
for name, (s, out) in FORMS.items():
    ex = S(s); parsed[name] = ex
    tab = {sym.name: tuple(sp.Rational(x) for x in D[sym.name]) for sym in ex.free_symbols}
    try:
        d = feynman.dim_of(ex, tab)
        ok = tuple(sp.Rational(x) for x in d) == tuple(sp.Rational(x) for x in OUT[out])
    except Exception as e:
        ok = False
    if not ok:
        bad.append(name)
print(f"homogeneity: {len(FORMS) - len(bad)} of {len(FORMS)} pass; failures: {bad}")
print("\npi nodes:")
for name, ex in parsed.items():
    for t in sp.preorder_traversal(ex):
        if t.is_Mul and t.has(sp.pi):
            coef = [f for f in t.args if f.is_Rational or f == sp.pi or (f.is_Pow and f.base == sp.pi)]
            ls = [(f.base.name if f.is_Pow else f.name, f.exp if f.is_Pow else 1) for f in t.args if (f.is_Symbol or (f.is_Pow and f.base.is_Symbol)) and (f.base.name if f.is_Pow else f.name) in ("r", "R", "L", "z", "d")]
            print(f"  {name:26s} | {str(t)[:60]:60s} | coefficient {sp.Mul(*coef)} | lengths {ls}")
            break
