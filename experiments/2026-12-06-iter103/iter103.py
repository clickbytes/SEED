"""Iteration 103: closure of relations among constants (CODATA 2022, PDG 2024)."""
from __future__ import annotations
import math
from seed import codata
R = codata.parse()
def v(n): return R[n].value
def u(n): return R[n].relative_uncertainty if not R[n].exact else 0.0
pi = math.pi
a, me, h, c, e, kB = v("fine-structure constant"), v("electron mass"), v("Planck constant"), v("speed of light in vacuum"), v("elementary charge"), v("Boltzmann constant")
hbar = h / (2 * pi)
# (name, CODATA row, formula value, [(parent row, exponent)])
rels = [
    ("Rydberg constant R = alpha^2 m_e c / (2h)", "Rydberg constant", a**2 * me * c / (2 * h), [("fine-structure constant", 2), ("electron mass", 1)]),
    ("Bohr radius a0 = hbar / (m_e c alpha)", "Bohr radius", hbar / (me * c * a), [("fine-structure constant", -1), ("electron mass", -1)]),
    ("Hartree energy E_h = alpha^2 m_e c^2", "Hartree energy", a**2 * me * c**2, [("fine-structure constant", 2), ("electron mass", 1)]),
    ("classical electron radius r_e = alpha hbar / (m_e c)", "classical electron radius", a * hbar / (me * c), [("fine-structure constant", 1), ("electron mass", -1)]),
    ("Compton wavelength = h / (m_e c)", "Compton wavelength", h / (me * c), [("electron mass", -1)]),
    ("Bohr magneton = e hbar / (2 m_e)", "Bohr magneton", e * hbar / (2 * me), [("electron mass", -1)]),
    ("epsilon_0 = e^2 / (2 alpha h c)", "vacuum electric permittivity", e**2 / (2 * a * h * c), [("fine-structure constant", -1)]),
    ("mu_0 = 2 alpha h / (e^2 c)", "vacuum mag. permeability", 2 * a * h / (e**2 * c), [("fine-structure constant", 1)]),
    ("Stefan-Boltzmann = 2 pi^5 k^4 / (15 h^3 c^2)", "Stefan-Boltzmann constant", 2 * pi**5 * kB**4 / (15 * h**3 * c**2), []),
    ("weak mixing angle = 1 - (M_W/M_Z)^2 (on-shell)", "weak mixing angle", 1 - v("W to Z mass ratio")**2, [("W to Z mass ratio", 2)]),
]
print("1. Relations inside CODATA 2022 (imposed by the adjustment; expectation: all close to < 0.1 sigma)\n")
print(f"{'relation':52s} {'computed':>22s} {'CODATA':>22s} {'diff/sigma':>10s}")
for name, row, val, parents in rels:
    s_rel = math.sqrt(u(row)**2 + sum((k * u(p))**2 for p, k in parents))
    sig = abs(v(row)) * s_rel
    z = (val - v(row)) / sig if sig > 0 else (0.0 if abs(val / v(row) - 1) < 1e-9 else float("inf"))
    print(f"{name:52s} {val:22.12e} {v(row):22.12e} {z:10.3f}")

print("\n2. Relations between independent measurements (closes < 2 sigma; tension 2-5; does not close >= 5)\n")
def verdict(z): return "closes" if abs(z) < 2 else ("TENSION" if abs(z) < 5 else "DOES NOT CLOSE")
def cmp(label, x, sx, y, sy):
    z = (x - y) / math.hypot(sx, sy)
    print(f"{label:62s} diff = {x - y:+.3e} ({z:+.2f} sigma)  {verdict(z)}")
    return z
A = {"a_e": (137.035999166, 15e-9), "Rb": (137.035999206, 11e-9), "Cs": (137.035999046, 27e-9)}
cmp("alpha^-1: electron magnetic moment (QED) vs Rb recoil", *A["a_e"], *A["Rb"])
cmp("alpha^-1: electron magnetic moment (QED) vs Cs recoil", *A["a_e"], *A["Cs"])
cmp("alpha^-1: Rb recoil vs Cs recoil", *A["Rb"], *A["Cs"])
cmp("M_W: average without CDF II vs SM prediction [GeV]", 80.3692, 0.0133, 80.356, 0.005)
cmp("M_W: CDF II vs SM prediction [GeV]", 80.432, 0.016, 80.356, 0.005)
cmp("M_W: average with CDF II vs SM prediction [GeV]", 80.3946, 0.0115, 80.356, 0.005)
cmp("a_mu: experiment vs SM, PDG 2024 (data-driven HVP) [1e-9]", 1.13, 0.35, 0.0, 0.0)
# Koide with CODATA lepton masses
m1, m2, m3 = v("electron mass energy equivalent in MeV"), v("muon mass energy equivalent in MeV"), v("tau energy equivalent")
s3 = R["tau energy equivalent"].uncertainty
Q = (m1 + m2 + m3) / (math.sqrt(m1) + math.sqrt(m2) + math.sqrt(m3))**2
# predicted tau mass from Q = 2/3: solve for x = sqrt(m3)
s1, s2 = math.sqrt(m1) + math.sqrt(m2), m1 + m2
# (s2 + x^2) = 2/3 (s1 + x)^2  ->  x^2/3 - 4/3 s1 x + s2 - 2/3 s1^2 = 0
A_, B_, C_ = 1 / 3, -4 / 3 * s1, s2 - 2 / 3 * s1**2
x = (-B_ + math.sqrt(B_**2 - 4 * A_ * C_)) / (2 * A_)
print(f"\nKoide Q with CODATA masses = {Q:.8f} (2/3 = {2/3:.8f}); predicted m_tau = {x*x:.3f} MeV")
cmp("Koide: predicted m_tau vs CODATA m_tau [MeV] (no theory behind it)", x * x, 0.0, m3, s3)
