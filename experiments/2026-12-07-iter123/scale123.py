"""Iteration 123, as registered in docs/iterations/iter-123.md (sections 1 to 9): scale sensitivity table.

Exponent e = d ln O / d ln x of 22 observables with respect to the 32 pure numbers, at the reference values, exactly (sympy).
Controls C1 to C5 first; the table is read only if they hold. Values typed from memory are marked (m).
"""
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
import sympy as sp

from seed import codata
from seed.dimcheck import dimension_of
from seed.dimensions import Dimension
from seed.symbols import Registry

pi, sqrt = sp.pi, sp.sqrt
MPl = sp.Float("1.2209e19")                         # GeV
v0 = 246.22                                          # GeV
S = lambda n: sp.Symbol(n, positive=True)
names = ["alpha", "y_e", "s2w", "alpha_s", "r_mu", "r_tau", "y_u", "y_d", "y_s", "y_c", "y_b", "y_t", "CKM_s12", "CKM_s23", "CKM_s13", "CKM_delta",
         "mH_v", "theta_QCD", "m_nu", "dm21", "dm31", "PMNS_s12sq", "PMNS_s23sq", "PMNS_s13sq", "PMNS_delta", "v_MPl", "rho_L", "Omega_b", "Omega_c", "tau", "A_s", "n_s"]
assert len(names) == 32
X = {n: S(n) for n in names}
mq_ref = {"u": 2.16e-3, "d": 4.67e-3, "s": 0.0934, "c": 1.27, "b": 4.18, "t": 172.69}      # GeV (PDG, MS-bar; (m) for the exact numbers)
ref = {"alpha": 1 / 137.036, "y_e": 2 ** 0.5 * 0.51099895e-3 / v0, "s2w": 0.23129, "alpha_s": 0.1180, "r_mu": 206.7682830, "r_tau": 1776.86 / 0.51099895,
       "CKM_s12": 0.2250, "CKM_s23": 0.0418, "CKM_s13": 0.00369, "CKM_delta": 1.147, "mH_v": 125.25 / v0, "theta_QCD": 1e-10, "m_nu": 0.05e-9 / v0,
       "dm21": 7.49e-5 * 1e-18 / v0 ** 2, "dm31": 2.513e-3 * 1e-18 / v0 ** 2, "PMNS_s12sq": 0.307, "PMNS_s23sq": 0.56, "PMNS_s13sq": 0.02195, "PMNS_delta": 0.6 * 3.14159265,
       "v_MPl": v0 / 1.2209e19, "rho_L": 1.1e-123, "Omega_b": 0.02237, "Omega_c": 0.1200, "tau": 0.054, "A_s": 2.1e-9, "n_s": 0.965}
for q, m in mq_ref.items():
    ref["y_" + q] = 2 ** 0.5 * m / v0
assert set(ref) == set(names)
sub = {X[n]: sp.Float(ref[n], 30) for n in names}

a, ye, s2w, als = X["alpha"], X["y_e"], X["s2w"], X["alpha_s"]
v = X["v_MPl"] * MPl
me = ye * v / sqrt(2)
mmu, mtau = X["r_mu"] * me, X["r_tau"] * me
mq = {q: X["y_" + q] * v / sqrt(2) for q in mq_ref}
MZ = (v / 2) * sqrt(4 * pi * a) / sqrt(s2w * (1 - s2w))
b5, b4, b3 = sp.Rational(23, 3), sp.Rational(25, 3), 9
L5 = MZ * sp.exp(-2 * pi / (b5 * als))
L4 = L5 * (mq["b"] / L5) ** (sp.Rational(2, 3) / b4)
L3 = L4 * (mq["c"] / L4) ** (sp.Rational(2, 3) / b3)
mud0, ms0 = mq_ref["u"] + mq_ref["d"], mq_ref["s"]
kappa = sp.Float(0.93827) / L3.subs(sub)                             # fixes the unit of m_p at the reference; no effect on exponents
# revision 2 (external review): the sigma-term factors use quark masses over Lambda_3, so that m_p scales with Lambda_3 when every mass scales
L3ref = L3.subs(sub)
mp = kappa * L3 * (((mq["u"] + mq["d"]) / L3) / (mud0 / L3ref)) ** sp.Rational(5, 100) * ((mq["s"] / L3) / (ms0 / L3ref)) ** sp.Rational(3, 100)
mpi = (sp.Float(0.1349768) / sqrt(mud0 * L3.subs(sub))) * sqrt((mq["u"] + mq["d"]) * L3)
A_split = 2.52e-3 / (mq_ref["d"] - mq_ref["u"])                      # iteration 114 (m)
B_em = 1.00e-3 / ((1 / 137.036) * 0.93827)
Delta = A_split * (mq["d"] - mq["u"]) - B_em * a * mp
margin = Delta - me
GF = 1 / (sqrt(2) * v ** 2)
Vud2 = (1 - X["CKM_s12"] ** 2) * (1 - X["CKM_s13"] ** 2)
# revision 2 (external review): the phase-space integral of beta decay (no Coulomb or recoil corrections), q = Delta / m_e
qn = Delta / me
fps = sqrt(qn ** 2 - 1) * (2 * qn ** 4 - 9 * qn ** 2 - 8) / 15 + qn * sp.acosh(qn)
Gn = GF ** 2 * Vud2 * me ** 5 * fps
Tf = (sp.Float(0.8e-3) / (GF ** 2 * MPl).subs(sub) ** sp.Rational(-1, 3)) * (GF ** 2 * MPl) ** sp.Rational(-1, 3)
r = sp.exp(-Delta / Tf)
Yp = 2 * r / (1 + r)
EH = a ** 2 * me / 2
obs = {
    "1 hydrogen binding E_H": EH, "2 Bohr radius": 1 / (a * me), "3 fine-structure scale": a ** 4 * me, "4 hyperfine splitting": a ** 4 * me ** 2 / mp,
    "5 molecular vibration": EH * sqrt(me / mp), "6 molecular rotation": EH * me / mp, "7 Dirac limit 1/alpha (point nucleus)": 1 / a,
    "8 proton mass": mp, "9 pion mass": mpi, "10 neutron minus proton": Delta, "11 electron-capture margin": margin, "12 neutron decay rate": Gn,
    "13 helium fraction (crude)": Yp, "14 Chandrasekhar mass": MPl ** 3 / mp ** 2, "15 Higgs mass": X["mH_v"] * v,
    "16 W mass": (v / 2) * sqrt(4 * pi * a) / sqrt(s2w), "17 vacuum energy / m_p^4": X["rho_L"] * MPl ** 4 / mp ** 4, "18 dark / baryonic": X["Omega_c"] / X["Omega_b"],
    "19 fluctuation amplitude": sqrt(X["A_s"]), "20 m_e / m_p": me / mp, "21 muon decay rate": GF ** 2 * mmu ** 5 / (192 * pi ** 3),
    "22 tau leptonic rate": GF ** 2 * mtau ** 5 / (192 * pi ** 3),
}


def expo(O, x):
    return float(sp.N(x * sp.diff(O, x) / O, 15).subs(sub)) if False else float(sp.N((x * sp.diff(O, x) / O).subs(sub), 15))


print("== controls ==")
# C1 dimension check
reg = Registry()
for nm, dim, d in (("c", "velocity", ""), ("hbar", "action", ""), ("G", "gravitational_constant", ""), ("m_e", "mass", ""), ("m_p", "mass", ""), ("m_mu", "mass", "")):
    reg.define(nm, dim, d)
reg.define("alpha", "energy", "x")                      # replaced below by a dimensionless one
reg = Registry()
from seed.symbols import REGISTRY  # noqa: E402
for nm, dim in (("c", "velocity"), ("hbar", "action"), ("G", "gravitational_constant"), ("m_e", "mass"), ("m_p", "mass")):
    reg.define(nm, dim, nm)
reg.define("alpha", Dimension.of(), "fine-structure constant")
reg.define("m_mu", "mass", "muon")
reg.define("m_tau", "mass", "tau")
reg.define("G_F", Dimension.of(M=1, L=5, T=-2), "Fermi constant, energy times volume")
c, hb, G, m_e, m_p, al, mmu_, GFs, mtau_ = (sp.Symbol(n) for n in ("c", "hbar", "G", "m_e", "m_p", "alpha", "m_mu", "G_F", "m_tau"))
checks = {"1 E_H": (al ** 2 * m_e * c ** 2 / 2, "energy"), "2 a0": (hb / (al * m_e * c), "length"), "3 fs": (al ** 4 * m_e * c ** 2, "energy"),
          "4 hfs": (al ** 4 * m_e ** 2 * c ** 2 / m_p, "energy"), "7 1/alpha": (1 / al, None), "14 M_Ch": ((hb * c / G) ** sp.Rational(3, 2) / m_p ** 2, "mass"),
          "21 muon rate": (GFs ** 2 * mmu_ ** 5 * c ** 4 / (192 * sp.pi ** 3 * hb ** 7), "frequency"),
          "22 tau rate": (GFs ** 2 * mtau_ ** 5 * c ** 4 / (192 * sp.pi ** 3 * hb ** 7), "frequency")}
from seed.dimensions import named  # noqa: E402
c1 = True
for k, (expr, want) in checks.items():
    try:
        d = dimension_of(expr, reg)
        ok = (d == named(want)) if want else d.is_dimensionless
    except Exception as exc:
        ok, d = False, repr(exc)
    c1 &= ok
    print(f"   C1 {k}: {'ok' if ok else 'FAIL ' + str(d)}")
print("C1:", "met" if c1 else "NOT MET")
rows = codata.parse()
Ry_eV = rows["Rydberg constant times hc in eV"].value
EH_eV = (1 / 137.035999177) ** 2 * rows["electron mass energy equivalent in MeV"].value * 1e6 / 2
a0_m = rows["reduced Planck constant"].value / (rows["fine-structure constant"].value * rows["electron mass"].value * 299792458.0) if "reduced Planck constant" in rows else None
if a0_m is None:
    a0_m = 1.054571817e-34 / (rows["fine-structure constant"].value * rows["electron mass"].value * 299792458.0)
c2 = abs(EH_eV / Ry_eV - 1) < 1e-3 and abs(a0_m / rows["Bohr radius"].value - 1) < 1e-3
print(f"C2: E_H {EH_eV:.6f} eV vs Rydberg {Ry_eV:.6f} (rel {EH_eV / Ry_eV - 1:.1e}); a0 {a0_m:.6e} vs {rows['Bohr radius'].value:.6e} (rel {a0_m / rows['Bohr radius'].value - 1:.1e}):", "met" if c2 else "NOT MET")
print("   (C2 checks the code against the definitions: both are identities for an infinitely heavy nucleus; the measured ionisation energy of hydrogen is about 13.598 eV, so C2 says nothing about how well the formulas describe the atom)")
E = {k: [expo(O, X[n]) for n in names] for k, O in obs.items()}
mpE = dict(zip(names, E["8 proton mass"]))
c3 = abs(mpE["alpha_s"]) > 1 and all(abs(mpE["y_" + q]) <= 0.1 for q in mq_ref)
print(f"C3: proton mass exponent in alpha_s {mpE['alpha_s']:.2f}; in y_u, y_d, y_s, y_c, y_b, y_t " + ", ".join(f"{mpE['y_' + q]:.3f}" for q in "udscbt"), ":", "met" if c3 else "NOT MET")
dE = dict(zip(names, E["10 neutron minus proton"]))
c4 = dE["y_d"] > 0 and dE["y_u"] < 0 and dE["alpha"] < 0
print(f"C4: neutron-proton difference exponents y_d {dE['y_d']:+.2f}, y_u {dE['y_u']:+.2f}, alpha {dE['alpha']:+.2f}:", "met" if c4 else "NOT MET")
# C5: iteration 114 semantics: only the electromagnetic term scales, m_p fixed
Q_part, EM_part, me_MeV = 2.52, 1.00, 0.51099895
f_crit = (Q_part - me_MeV) / EM_part
g_crit = (me_MeV + EM_part) / Q_part
dsub = dict(sub)
margin_fn = sp.lambdify((a, X["y_d"], X["y_u"]), (A_split * (mq["d"] - mq["u"]) - B_em * a * sp.Float(0.93827) - me).subs({k: v_ for k, v_ in sub.items() if k not in (a, X["y_d"], X["y_u"])}), "math")
def solve(fn, lo, hi):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(lo) * fn(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2
f_num = solve(lambda f: margin_fn(ref["alpha"] * f, ref["y_d"], ref["y_u"]), 0.5, 10)
g_num = solve(lambda g: margin_fn(ref["alpha"], ref["y_d"] * g, ref["y_u"] * g), 0.05, 2)
c5 = abs(f_num - 2.01) < 0.02 and abs(g_num - 0.60) < 0.02
print(f"C5: threshold in alpha multiple {f_num:.3f} (iteration 114: 2.01), in quark-splitting multiple {g_num:.3f} (0.60); closed forms {f_crit:.3f}, {g_crit:.3f}:", "met" if c5 else "NOT MET")
if not all((c1, c2, c3, c4, c5)):
    print("A CONTROL FAILED: the table is not read.")
    sys.exit(1)

M = np.array([E[k] for k in obs])
print("\n== exponents: observables (rows) by the inputs that matter (|e| > 0.1 for at least one observable, and the borderline ones) ==")
thr = 0.1
used = [j for j in range(32) if np.any(np.abs(M[:, j]) > 0.03)]
print(f"{'observable':40s}" + "".join(f"{names[j][:9]:>10s}" for j in used))
for i, k in enumerate(obs):
    print(f"{k:40s}" + "".join(f"{M[i, j]:10.2f}" if abs(M[i, j]) > 0.03 else f"{'.':>10s}" for j in used))
print("\n== gates ==")
per = [(k, [names[j] for j in range(32) if abs(M[i, j]) > thr]) for i, k in enumerate(obs)]
for k, lst in per:
    print(f"   {k:40s} {len(lst):2d} inputs matter: {', '.join(lst)}")
b1 = max(len(l) for _, l in per) <= 8
silent = {t: [names[j] for j in range(32) if np.all(np.abs(M[:, j]) <= t)] for t in (0.03, 0.1, 0.3)}
print(f"B1 (no observable depends on more than 8 inputs; maximum {max(len(l) for _, l in per)}):", "met" if b1 else "NOT MET")
print(f"B3 (at least 18 inputs silent; {len(silent[0.1])} at threshold 0.1):", "met" if len(silent[0.1]) >= 18 else "NOT MET")
print(f"   silent inputs at 0.1: {silent[0.1]}")
print(f"   number of silent inputs at thresholds 0.03 / 0.1 / 0.3: {len(silent[0.03])} / {len(silent[0.1])} / {len(silent[0.3])} (sensitivity of the reading, not gated)")
border = sorted({(names[j], round(float(M[i, j]), 3), k) for i, k in enumerate(obs) for j in range(32) if 0.05 <= abs(M[i, j]) <= 0.2})
print("   borderline entries (0.05 <= |e| <= 0.2):", border)
sv = np.linalg.svd(M, compute_uv=False)
rank = int(np.sum(sv > 1e-9 * sv[0]))
Mz = np.where(np.abs(M) > thr, M, 0.0)
svz = np.linalg.svd(Mz, compute_uv=False)
rankz = int(np.sum(svz > 1e-9 * svz[0]))
print(f"   rank of the 22 x 32 matrix {rank}; effective rank (entries with |e| <= 0.1 set to 0) {rankz}; directions in input space that no observable of the list feels: {32 - rank} (exact), {32 - rankz} (effective)")

print()
print("== margin table (the stability question is not read through a derivative) ==")
mfull = sp.lambdify((a, X["y_d"], X["y_u"]), margin.subs({k: v_ for k, v_ in sub.items() if k not in (a, X["y_d"], X["y_u"])}), "math")
m_meas = 939.56542194 - 938.27208943 - 0.51099895069
m_ref = mfull(ref["alpha"], ref["y_d"], ref["y_u"]) * 1e3
print(f"   reference margin m_n - m_p - m_e: model {m_ref:.3f} MeV; from measured masses {m_meas:.4f} MeV; the model is off by {m_ref - m_meas:.3f} MeV, {100 * (m_ref - m_meas) / m_meas:.0f}% of the measured margin")
print("   two conventions, each with its own verdict:")
print("     A: only the electromagnetic term follows alpha, m_p fixed (iteration 114)")
print("     B: m_p also follows alpha through M_Z at fixed alpha_s(M_Z) (the one-loop model of this iteration)")
lab = lambda m: "stable" if m > 0 else "capture allowed"
for f in (0.5, 1.0, 1.5, 1.6, 1.7, 2.0, 2.5, 3.0):
    A_ = margin_fn(ref["alpha"] * f, ref["y_d"], ref["y_u"]) * 1e3
    B_ = mfull(ref["alpha"] * f, ref["y_d"], ref["y_u"]) * 1e3
    print(f"      alpha x {f:3.1f}:  A {A_:+7.3f} MeV ({lab(A_)})   B {B_:+7.3f} MeV ({lab(B_)})")
print("   along the quark-mass difference (y_u and y_d scaled together, alpha fixed):")
for g in (0.3, 0.5, 0.6, 0.8, 1.0, 1.5):
    A_ = margin_fn(ref["alpha"], ref["y_d"] * g, ref["y_u"] * g) * 1e3
    B_ = mfull(ref["alpha"], ref["y_d"] * g, ref["y_u"] * g) * 1e3
    print(f"      splitting x {g:3.1f}:  A {A_:+7.3f} MeV ({lab(A_)})   B {B_:+7.3f} MeV ({lab(B_)})")
f_full = solve(lambda f: mfull(ref["alpha"] * f, ref["y_d"], ref["y_u"]), 0.5, 10)
g_full = solve(lambda g: mfull(ref["alpha"], ref["y_d"] * g, ref["y_u"] * g), 0.05, 2)
print(f"   thresholds: convention A alpha x {f_num:.2f}, splitting x {g_num:.2f}; convention B alpha x {f_full:.2f}, splitting x {g_full:.2f}")
print("   both inherit the model's error at the reference (above); neither is a confidence interval; the published two-parameter boundary (Borsanyi et al. 2015, figure 3) was not read")
print()
print("== neutron decay: phase space (revision 2) ==")
eD = expo(Gn, X["y_d"]); eE = expo(Gn, X["y_e"])
q0 = float((Delta / me).subs(sub))
fq = lambda q: (q * q - 1) ** 0.5 * (2 * q ** 4 - 9 * q * q - 8) / 15 + q * np.arccosh(q)
dlnf = lambda q, h=1e-6: (np.log(fq(q * (1 + h))) - np.log(fq(q * (1 - h)))) / (2 * h)
qm = 1.29333236 / 0.51099895
print(f"   q = Delta / m_e: model {q0:.3f}; measured {qm:.3f}. d ln Gamma / d ln Delta at fixed m_e: model {dlnf(q0):.2f}, measured point {dlnf(qm):.2f}; d ln Gamma / d ln m_e at fixed Delta: model {5 - dlnf(q0):.2f}, measured point {5 - dlnf(qm):.2f}")
print(f"   at q -> 1 (Delta -> m_e) the rate goes to zero: f(1.001) = {fq(1.001):.2e}")
