"""Numbers used by docs/synthesis.md. Arithmetic on ledger/CODATA values and textbook formulas; no new claim."""
import math, random, statistics
# --- 1. charged-fermion masses (MeV): leptons CODATA 2022, quarks as in src/seed/ledger.py (MS-bar, PDG-type values)
m = {"e": 0.51099895, "mu": 105.6583755, "tau": 1776.86, "u": 2.16, "d": 4.67, "s": 93.4, "c": 1270.0, "b": 4180.0, "t": 172690.0}
lg = sorted(math.log10(v) for v in m.values())
print("1. log10 masses (MeV), sorted:", [round(x, 2) for x in lg])
print(f"   span {lg[-1]-lg[0]:.2f} decades; mean {statistics.mean(lg):.2f}, sd {statistics.stdev(lg):.2f}; gaps", [round(b-a, 2) for a, b in zip(lg, lg[1:])])
def ks_uniform(x, lo, hi):
    n = len(x); x = sorted(x); return max(max(abs((i + 1) / n - (v - lo) / (hi - lo)), abs(i / n - (v - lo) / (hi - lo))) for i, v in enumerate(x))
obs = ks_uniform(lg, lg[0], lg[-1]); rng = random.Random(7); cnt = 0; N = 20000
for _ in range(N):
    s = sorted(rng.uniform(lg[0], lg[-1]) for _ in range(7)) ; s = [lg[0]] + s + [lg[-1]]
    cnt += ks_uniform(s, lg[0], lg[-1]) <= obs
print(f"   Kolmogorov distance to log-uniform {obs:.3f}; share of log-uniform draws (same ends, 9 points) at least as close {cnt/N:.2f}")
fam = {"charged leptons": ("e","mu","tau"), "up-type": ("u","c","t"), "down-type": ("d","s","b")}
for k, (a, b, c) in fam.items(): print(f"   {k}: decades between generations {math.log10(m[b]/m[a]):.2f}, {math.log10(m[c]/m[b]):.2f}")
# --- 2. tuning numbers: non-decoupling parameters (the places where a stabilising variable has been proposed)
G=6.67430e-11; c=299792458.0; hbar=1.054571817e-34
rho_planck = c**5/(hbar*G**2)            # kg/m^3
H0 = 67.4e3/3.0856775814913673e22        # 1/s (Planck 2018 H0 = 67.4 km/s/Mpc; typed from memory)
rho_crit = 3*H0**2/(8*math.pi*G); rho_L = 0.685*rho_crit
print(f"2. cosmological constant: rho_Lambda = {rho_L:.2e} kg/m^3 (Omega_L 0.685, H0 67.4: from memory); Planck density {rho_planck:.2e}; ratio {rho_L/rho_planck:.1e}")
mP_GeV = math.sqrt(hbar*c/G)*c**2/1.602176634e-10
print(f"   Planck mass {mP_GeV:.3e} GeV; (m_H/M_Pl)^2 = {(125.25/mP_GeV)**2:.1e}; (v/M_Pl)^2 = {(246.22/mP_GeV)**2:.1e}")
print("   theta_QCD: neutron electric dipole bound |theta| < ~1e-10 (from memory, not checked)")
# --- 3. entropy of distributions with the same variance (maximum-entropy check): normal beats Laplace and uniform
H_norm = 0.5*math.log(2*math.pi*math.e)          # sigma = 1
H_lap = 1 + math.log(2*(1/math.sqrt(2)))         # Laplace scale b = 1/sqrt 2
H_uni = math.log(2*math.sqrt(3))
print(f"3. differential entropy at unit variance: normal {H_norm:.3f} (contains pi and e), Laplace {H_lap:.3f}, uniform {H_uni:.3f}")
# --- 4. isoperimetric quotient S^3/V^2 (smaller = rounder); sphere minimum 36 pi
print(f"4. S^3/V^2: sphere {36*math.pi:.1f}, cube {216}, regular tetrahedron {216*math.sqrt(3):.1f}")
# --- 5. Kepler trichotomy: e^2 = 1 + 2 E L^2/(m k^2), check radius extrema r = L^2/(m k (1 +- e)) satisfy E = L^2/(2 m r^2) - k/r
m_, k_, L_ = 1.0, 1.0, 0.8
for E in (-0.3, 0.0, 0.4):
    e = math.sqrt(1 + 2*E*L_**2/(m_*k_**2)); rmin = L_**2/(m_*k_*(1+e)); chk = L_**2/(2*m_*rmin**2) - k_/rmin
    print(f"5. E={E:+.1f}: eccentricity {e:.3f} ({'ellipse' if e<1-1e-12 else 'parabola' if abs(e-1)<1e-12 else 'hyperbola'}); E recovered at r_min {chk:+.3f}")
# --- 6. hydrogen: degeneracy n^2 (orbital) = SO(4); sum_{l<n}(2l+1)
print("6. hydrogen degeneracy n^2:", [sum(2*l+1 for l in range(n)) for n in range(1, 6)])
