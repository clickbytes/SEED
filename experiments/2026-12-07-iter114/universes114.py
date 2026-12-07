"""Iteration 114, as registered in docs/iterations/iter-114.md."""
import math, sys
from pathlib import Path
import sympy as sp
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from seed import codata, meter

print("== A. hypercharges forced by anomaly cancellation ==")
yQ, yu, yd, yL, ye = sp.symbols("yQ yu yd yL ye")
mult = {yQ: 6, yu: 3, yd: 3, yL: 2, ye: 1}
eqs = [sp.Eq(2*yQ + yu + yd, 0),                                   # SU(3)^2 U(1): Q is a doublet (2), u^c and d^c singlets
       sp.Eq(3*yQ + yL, 0),                                        # SU(2)^2 U(1): Q has 3 colours, L one
       sp.Eq(sum(m*y for y, m in mult.items()), 0),                # gravitational
       sp.Eq(sum(m*y**3 for y, m in mult.items()), 0)]             # U(1)^3
sols = sp.solve([e.subs(yQ, sp.Rational(1, 6)) for e in eqs], [yu, yd, yL, ye], dict=True)
for s in sols: print("   solution with yQ = 1/6:", s)
sm = {yu: sp.Rational(-2, 3), yd: sp.Rational(1, 3), yL: sp.Rational(-1, 2), ye: 1}
ok = any(all(s[k] == v for k, v in sm.items()) for s in sols)
print("   GATE A (SM hypercharges are a solution):", "met" if ok else "NOT MET")
# electric charges Q = T3 + Y; u^c has Y = -2/3 so u_R has +2/3
Qu = sp.Rational(1, 2) + sp.Rational(1, 6); Qd = -sp.Rational(1, 2) + sp.Rational(1, 6); Qe = -sp.Rational(1, 2) - sp.Rational(1, 2)
print(f"   charges: up {Qu}, down {Qd}, electron {Qe}; proton uud = {2*Qu+Qd}; hydrogen = {2*Qu+Qd+Qe}; neutron udd = {Qu+2*Qd}")
for s in sols:
    if s != sm and all(v != 0 for v in s.values()):
        print("   the other solution relabels u^c and d^c:", s)

print("\n== B. structures set by constants ==")
rows = codata.parse()
def v(name): return rows[name].value
alpha = v("fine-structure constant"); me = v("electron mass energy equivalent in MeV")
mp = v("proton mass energy equivalent in MeV"); mn = v("neutron mass energy equivalent in MeV"); md = v("deuteron mass energy equivalent in MeV")
aS, aC, aA = 18.3, 0.714, 23.2      # MeV, liquid-drop coefficients typed from memory
def nuclear_limit(f):
    ac = aC * f; best = None
    for A in range(2, 2000):
        Z = A / (2 + (ac / (2 * aA)) * A ** (2 / 3))
        if Z * Z / A < 2 * aS / ac: best = (Z, A)
        else: break
    return best
Zn, An = nuclear_limit(1.0)
print(f"   real alpha: Dirac limit Z < 1/alpha = {1/alpha:.3f}; liquid-drop fission limit Z = {Zn:.1f} (A = {An})")
gateB = 100 <= Zn <= 130
print("   SANITY GATE B (liquid-drop limit in [100, 130]):", "met" if gateB else "NOT MET")
if gateB:
    for f in (0.5, 1, 2, 3):
        z, a = nuclear_limit(f)
        print(f"   alpha x {f}: largest atom (Dirac) Z < {1/(alpha*f):6.1f}; largest nucleus (liquid drop) Z about {z:6.1f}; binding of heaviest nuclei limited by alpha in both")
Q = mn - mp - me; Bd = mp + mn - md
print(f"   hydrogen: m_n - m_p - m_e = {Q:.4f} MeV (> 0: electron capture on the proton forbidden)")
print(f"   deuteron binding m_p + m_n - m_d = {Bd:.4f} MeV ({Bd/(mp+mn):.2e} of its mass)")
qcd, em = 2.52, -1.00   # MeV, lattice split from memory
f_crit = (qcd - me) / -em
print(f"   linear split m_n - m_p = {qcd} (quarks) {em:+} x f (electromagnetic, f = alpha factor) = {qcd+em:.2f} MeV at f = 1 (measured {mn-mp:.3f})")
print(f"   hydrogen becomes unstable (m_n - m_p < m_e) at alpha x {f_crit:.2f}; with alpha fixed, at a quark-mass splitting x {(me - em)/qcd:.2f}")

print("\n== C. dark matter and cosmic coincidences (meter, 4 leaves, 4000 nulls) ==")
Oc, Ob, Om = 0.1200, 0.02237, 0.315
c = 299792458.0; Mpc = 3.0856775814913673e22
targets = [
    ("Omega_c / Omega_b", Oc / Ob, math.hypot(0.0012 / Oc, 0.00015 / Ob)),
    ("Omega_Lambda / Omega_m", (1 - Om) / Om, 0.007 / Om / (1 - Om)),
    ("g-dagger / (c H0), H0 = 67.4", 1.20e-10 / (c * 67.4e3 / Mpc), math.hypot(0.24 / 1.20, 0.5 / 67.4)),
    ("g-dagger / (c H0), H0 = 73 (memory)", 1.20e-10 / (c * 73e3 / Mpc), math.hypot(0.24 / 1.20, 1.0 / 73)),
]
levels = meter.enumerate_levels([t for _, t, _ in targets], max_leaves=4)
for name, t, u in targets:
    cal = meter.calibrate(t, u, levels)
    best = min(cal.sizes, key=lambda s: s.p_chance)
    within = [s for s in cal.sizes if s.rel_error <= u]
    print(f"   {name:36s} = {t:.4f} +- {u:.1%}: best {best.formula} (error {best.rel_error:.2%}, p {best.p_chance:.3f}); corrected p = {cal.corrected_p:.3f}; "
          f"{'beyond chance' if cal.corrected_p < 0.01 else 'not beyond chance'}; smallest formula within the uncertainty: {within[0].formula if within else 'none'}")
print(f"   1/(2 pi) = {1/(2*math.pi):.4f} for comparison with g-dagger/(c H0)")
# WIMP miracle
GeV2_to_cm2 = 0.3894e-27; alphaW = alpha / 0.23129 * (alpha * 0 + 1) * 1.0
alphaW = (1 / 127.93) / 0.23129                                # alpha_W at M_Z from PDG values in data/pdg-2024
lo = alphaW**2 / 1000**2 * GeV2_to_cm2 * c * 100; hi = alphaW**2 / 100**2 * GeV2_to_cm2 * c * 100
print(f"   WIMP: alpha_W = {alphaW:.4f}; sigma v = alpha_W^2/m^2 spans {lo:.1e} (1 TeV) to {hi:.1e} cm^3/s (100 GeV); relic value about 2-3e-26 (memory) lies inside a range of {math.log10(hi/lo):.0f} decades")
