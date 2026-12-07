"""Iteration 118, as registered in docs/iterations/iter-118.md. Values typed from memory are labelled (m)."""
import math, itertools
from math import comb, log10, pi, sqrt, exp, log
v = 246.22; MPl = 1.2209e19                         # GeV
mH = 125.25
rho_L_over_MPl4 = 1.1e-123                          # iteration 112 / synthesis (H0 and Omega_L from memory)
items = []
def add(name, cls, x, note=""):
    items.append((name, cls, x, abs(log10(x)), note))
add("Higgs mu^2 / M_Pl^2", "relevant", (mH / MPl) ** 2)
add("cosmological term / M_Pl^4", "relevant", rho_L_over_MPl4, "H0 = 67.4, Omega_L = 0.685 (Planck 2018 from search summary)")
add("alpha", "marginal", 1 / 137.036); add("sin^2 theta_W", "marginal", 0.23129); add("alpha_s", "marginal", 0.1180)
masses = {"e": 0.51099895e-3, "mu": 0.1056583755, "tau": 1.77686, "u": 2.16e-3, "d": 4.67e-3, "s": 0.0934, "c": 1.27, "b": 4.18, "t": 172.69}
for k, m in masses.items(): add(f"Yukawa {k}", "marginal", sqrt(2) * m / v)
for nm, x in (("CKM sin12", 0.2250), ("CKM sin23", 0.0418), ("CKM sin13", 0.00369), ("CKM delta/pi", 0.363)): add(nm, "marginal", x, "(m)")
for nm, x in (("PMNS sin12", 0.554), ("PMNS sin23", 0.739), ("PMNS sin13", 0.148), ("PMNS delta/pi", 0.6)): add(nm, "marginal", x, "(m)")
add("Higgs quartic m_H^2/(2 v^2)", "marginal", mH ** 2 / (2 * v ** 2))
add("theta_QCD (lower bound)", "marginal", 1e-10, "neutron dipole bound (m)")
for i in (1, 2, 3): add(f"neutrino mass {i} / v (0.05 eV placeholder)", "neutrino", 0.05e-9 / v, "(m)")
add("Newton's constant: (m_p/M_Pl)^2", "irrelevant_G", (0.93827 / MPl) ** 2)
for nm, x in (("Omega_b h^2", 0.02237), ("Omega_c h^2", 0.1200), ("tau", 0.054), ("A_s", 2.1e-9), ("n_s", 0.965)): add(nm, "initial", x, "(m) for tau, A_s, n_s")
print(f"{len(items)} items (the plan counts 33 inputs: 28 + 5; the Higgs quartic is the same number as m_H already in the ledger, so it replaces one of the two Higgs-sector entries; see report)")
def rank_test(rel_names, pool):
    pool = sorted(pool, key=lambda t: -t[3]); names = [t[0] for t in pool]
    ranks = [names.index(n) + 1 for n in rel_names]; obs = sum(ranks); n = len(pool)
    cnt = sum(1 for a, b in itertools.combinations(range(1, n + 1), 2) if a + b <= obs)
    return ranks, n, cnt / comb(n, 2)
rel = ["Higgs mu^2 / M_Pl^2", "cosmological term / M_Pl^4"]
print("\n== ranking by smallness (decades) ==")
for nm, cls, x, s, note in sorted(items, key=lambda t: -t[3])[:12]: print(f"  {s:7.1f}  {cls:12s} {nm}  {note}")
print("\n== GATE D: relevant parameters in the ranking ==")
for label, pool in (("main (no G, neutrinos as Dirac Yukawas)", [t for t in items if t[1] != "irrelevant_G"]),
                    ("no G, no neutrino masses", [t for t in items if t[1] not in ("irrelevant_G", "neutrino")]),
                    ("with G, neutrinos as Dirac Yukawas", items),
                    ("with G, no neutrino masses", [t for t in items if t[1] != "neutrino"])):
    ranks, n, p = rank_test(rel, pool)
    print(f"  {label:45s}: n = {n}, ranks of the two relevant numbers {ranks}, exact p = {p:.4f}")
print("\n== C. dimensional transmutation (one loop) ==")
aZ = 0.1180; MZ = 91.1876; mt = 172.69
b5 = 23 / 3; b6 = 7.0
inv_t = 1 / aZ + b5 / (2 * pi) * log(mt / MZ)
inv_Pl = inv_t + b6 / (2 * pi) * log(MPl / mt)
Lam = MZ * exp(-2 * pi / (b5 * aZ))
print(f"  alpha_s^-1 at m_t = {inv_t:.2f}; at the Planck mass = {inv_Pl:.1f}  (alpha_s = {1/inv_Pl:.4f})")
print(f"  one-loop Lambda_QCD (5 flavours) = {Lam:.3f} GeV (two-loop MS-bar value is about 0.2 GeV, memory)")
print(f"  ln(M_Pl/Lambda_QCD) = {log(MPl/Lam):.1f}; (Lambda/M_Pl)^2 = 10^{-2*log10(MPl/Lam):.1f}; proton: (m_p/M_Pl)^2 = 10^{log10((0.93827/MPl)**2):.1f}")
print(f"  a change of alpha_s^-1 at the Planck scale by 1% ({inv_Pl*0.01:.2f}) changes Lambda_QCD by a factor {exp(2*pi/(b6)*inv_Pl*0.01):.2f}")
print("  contrast: the Higgs and cosmological terms are additive: a relative cancellation to 1e-34 and 1e-123 would be needed")
