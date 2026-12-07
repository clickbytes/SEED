"""Iteration 125, as registered in docs/iterations/iter-125.md: map of the conditions for hydrogen and deuterium.

Inputs (all read from sources, see the plan): Borsanyi et al. 2015 Table 1 (QCD +2.52, QED -1.00 MeV; errors) and figure 3 (read by eye);
Baeza-Ballesteros et al. 2026 Table II (unitary pion mass 213(13) Weinberg, 228(13) KSW).
"""
import numpy as np

ME = 0.51099895
QCD, QCD_ERR = 2.52, (0.17 ** 2 + 0.24 ** 2) ** 0.5
QED, QED_ERR = -1.00, (0.07 ** 2 + 0.14 ** 2) ** 0.5
MEAS_SPLIT = 1.29333236
MEAS_MARGIN = MEAS_SPLIT - ME
MPI_PHYS = 138.0


def delta(x, y): return QCD * y + QED * x                       # neutron minus proton, MeV
def y_boundary(x, w=1.0): return (ME * w - QED * x) / QCD       # Delta = m_e w
def y_zero(x): return (-QED * x) / QCD                          # Delta = 0


print("== gates ==")
fig = {0: (0.23, 0.25), 1: (0.66, 0.68), 2: (0.98, 1.10)}      # read by eye from figure 3; reading error about 0.03
g1 = True
for x, (lo, hi) in fig.items():
    mid = (lo + hi) / 2; yb = y_boundary(x); rel = abs(yb - mid) / mid
    inside = lo - 0.03 <= yb <= hi + 0.03
    g1 &= rel <= 0.30
    print(f"   x = {x}: figure {lo:.2f} to {hi:.2f} (mid {mid:.3f}); model {yb:.3f}; relative difference {100 * rel:.0f}%; inside the band widened by the reading error: {inside}")
print("H-G1 (within 30% at x = 0, 1, 2):", "met" if g1 else "NOT MET")
m_model = delta(1, 1) - ME
rel3 = abs(m_model - MEAS_MARGIN) / MEAS_MARGIN
g3 = rel3 <= 0.30
print(f"H-G3 physical-point margin: model {m_model:.3f} MeV, measured {MEAS_MARGIN:.4f} MeV, difference {100 * rel3:.0f}%:", "met (marginal)" if g3 else "NOT MET")
zs = {}
for name, m, e in (("Weinberg", 213.0, 13.0), ("KSW", 228.0, 13.0)):
    z = (m / MPI_PHYS) ** 2; ez = 2 * m * e / MPI_PHYS ** 2
    zs[name] = (z, ez)
    print(f"   deuteron threshold {name}: M_pi* = {m:.0f}({e:.0f}) MeV, z* = (M_pi*/138)^2 = {z:.2f} +- {ez:.2f}")
print("H-G2 (threshold with a stated uncertainty exists): met, with the limits listed in the plan")
g4 = (delta(1, 1) > ME) and (1.0 < min(v[0] for v in zs.values()))
print("H-G4 (physical point inside the allowed region: hydrogen stable, z = 1 below z*):", "met" if g4 else "NOT MET")
if not (g1 and g4):
    print("A GATE FAILED: the map is not read.")
    raise SystemExit(1)

print("\n== hydrogen: regimes in (x, y) at w = 1 (S stable, c capture allowed i.e. hydrogen unstable, p proton heavier than neutron: no hydrogen); P marks the physical point ==")
xs = [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3]
print("   y \\ x " + "".join(f"{x:>6.2f}" for x in xs))
for y in [2.0, 1.5, 1.25, 1.0, 0.75, 0.5, 0.25, 0.0, -0.25, -0.4]:
    row = ""
    for x in xs:
        d = delta(x, y)
        ch = "S" if d > ME else ("c" if d > 0 else "p")
        if x == 1 and y == 1.0: ch = "P"
        row += f"{ch:>6}"
    print(f"   {y:>5.2f} " + row)

print("\n== boundary and thresholds with uncertainty (errors of Table 1 combined in quadrature, independent normal: an assumption) ==")
rng = np.random.default_rng(20261503)
qcd = rng.normal(QCD, QCD_ERR, 200000); qed = rng.normal(QED, QED_ERR, 200000)
for x in (0, 1, 2):
    yb = (ME - qed * x) / qcd
    print(f"   x = {x}: y_b = {np.median(yb):.2f} (16th to 84th percentile {np.percentile(yb, 16):.2f} to {np.percentile(yb, 84):.2f})")
for y in (1.0,):
    xb = (qcd * y - ME) / (-qed)
    print(f"   at y = 1: alpha threshold x_b = {np.median(xb):.2f} (16th to 84th {np.percentile(xb, 16):.2f} to {np.percentile(xb, 84):.2f}); central {(QCD - ME) / -QED:.2f}")
print(f"   at x = 1: quark-difference threshold y_b = {y_boundary(1):.2f} central")
print("   electron mass along w (x = y = 1): hydrogen stable iff w < " + f"{delta(1, 1) / ME:.2f} (central); the proton decays instead if Delta < 0 at w-independent y < {y_zero(1):.2f}")
print("   caveat: in this model the splitting does not depend on the mean quark mass or on m_e; both are left fixed")

print("\n== deuteron: along z = (M_pi / 138)^2, mean light-quark mass at fixed QCD scale ==")
for name, (z, ez) in zs.items(): print(f"   {name}: bound for z < {z:.2f} +- {ez:.2f}")
zlo = min(z - e for z, e in zs.values()); zhi = max(z + e for z, e in zs.values())
print(f"   spread over both schemes and their errors: z* between {zlo:.2f} and {zhi:.2f}; physical point z = 1; the deuteron stays bound if the light-quark mass grows by less than a factor of about {np.mean([z for z, _ in zs.values()]):.1f}")
print("   the same source places the transition above the lightest simulated pion mass (200 MeV, z = 2.10) and gives no values below the physical mass")

print("\n== combined region and charges ==")
print("   hydrogen stable and deuteron bound: x and y in the S region of the table above AND z below z*, under the assumption that the two conditions are independent (not tested: no source computes them together)")
for x, y, z in ((1, 1, 1), (2.0, 1.0, 1), (1, 0.5, 1), (1, 1, 2.0), (1, 1, 3.0)):
    d = delta(x, y); h = "stable" if d > ME else ("capture allowed" if d > 0 else "proton decays")
    dd = "bound" if z < min(v[0] - v[1] for v in zs.values()) else ("undecided" if z < max(v[0] + v[1] for v in zs.values()) else "unbound")
    print(f"   x = {x}, y = {y}, z = {z}: hydrogen {h}; deuteron {dd}")
print("   charges (derived in the erratum of iteration 115, a property of the theory): standard H 0, D 0; B - L admixture epsilon: H 0, D epsilon; L_e - L_mu admixture epsilon: H epsilon, D epsilon")
