"""Iteration 129: published Higgs-vev windows set next to iteration 127 (post hoc reconciliation).

Plan: docs/iterations/iter-129.md. All energies in MeV; k is the multiplier of the Higgs vev
(all fermion masses times k; alpha and the QCD scale fixed, as on line D1 of iteration 127).
"""
from __future__ import annotations

ME = 0.51100
D = 1.2933      # measured neutron minus proton
BD = 2.2246     # measured deuteron binding energy
MODELS = {"M1 (Borsanyi central)": (2.52, 1.00), "M2 (anchored)": (2.161, 0.868)}  # quark part, electromagnetic part
ZS = {"Weinberg": 2.38, "KSW": 2.73}  # deuteron unbinding thresholds of iteration 127, in (m_u + m_d) / physical


def hydrogen_edge(q: float, e: float) -> float:
    """k below which p + e -> n + nu opens: q k - e - ME k = 0."""
    return e / (q - ME)


def weak_edge_fixed(q: float, e: float) -> float:
    """k above which d -> p p e nu opens with the binding energy fixed: BD = q k - e - ME k."""
    return (BD + e) / (q - ME)


def weak_edge_linear(q: float, e: float, zs: float) -> float:
    """The same with BD falling linearly to zero at k = zs: BD (zs - k)/(zs - 1) = (q - ME) k - e."""
    a = BD / (zs - 1)
    return (a * zs + e) / (q - ME + a)


print("=== Controls of the reading ===")
eps = 0.5
c1 = eps / (D + eps - ME)
print(f"C1 Damour-Donoghue lower edge, eps = 0.5: k > {c1:.3f}   (printed 0.39)")
c2 = [(3.9 + a) / (2.5 + a) for a in (5.5, 1.3)]
c2b = [1 + 2.2 / a for a in (5.5, 1.3)]
print(f"C2 Agrawal et al. eq. 3, a = 5.5 and 1.3: weak decay at k = {c2[0]:.2f}, {c2[1]:.2f}   (printed 1.2, 1.4)")
print(f"   unbinding at k = {c2b[0]:.2f}, {c2b[1]:.2f}   (printed 1.4, 2.7)")
f, epsA, B, md0 = 0.107, 1.7, 10.0, 4.7
lo, hi = epsA / ((1 - f) * md0), (epsA + B) / ((1 - f) * md0)
print(f"C3 Adams eq. 21 with m_d0 = {md0} (my assumption): {lo:.2f} < m_d/m_d0 < {hi:.2f}   (printed 0.40, 2.7); ratio {hi / lo:.2f} (printed 6.9)")
pairs = [(c1, 0.39), (c2[0], 1.2), (c2[1], 1.4), (c2b[0], 1.4), (c2b[1], 2.7)]
ok = all(abs(a - b) < 0.02 for a, b in pairs)
print(f"gate as written in the plan (C1 and C2 within 0.02 of the printed values): {'met' if ok else 'NOT met'}; largest difference {max(abs(a - b) for a, b in pairs):.3f}")
print(f"   every value equals the printed one when rounded to the printed number of digits: {all(float(f'{a:.{len(str(b).split(chr(46))[1])}f}') == b for a, b in pairs)}")
print(f"   C3: lower value reproduced, upper value {hi:.2f} against the printed 2.7 ({'reproduced' if abs(hi - 2.7) < 0.05 else 'not reproduced to two digits; it depends on the assumed m_d0'})")

print()
print("=== Lower edge: hydrogen (p + e -> n + nu closed) ===")
print("   the condition is the same in every source; the input that differs is the electromagnetic part of n - p")
for name, e in (("Damour-Donoghue 2008 (potential and bag models)", 0.5), ("M2 of iteration 127 (anchored to the measured splitting)", 0.868), ("M1 of iteration 127 (Borsanyi et al. 2015, lattice)", 1.00), ("Agrawal et al. 1997 (quoted in their section 3)", 1.7)):
    print(f"   electromagnetic part {e:5.3f}: k > {e / (D + e - ME):.3f}    [{name}; quark part set to 1.2933 + e]")
for name, (q, e) in MODELS.items():
    print(f"   {name}: quark part {q}, electromagnetic part {e}: k > {hydrogen_edge(q, e):.3f}")

print()
print("=== A condition not asked in iterations 125 and 127: d -> p p e nu ===")
print("   closed iff B_d > m_n - m_p - m_e; at k = 1: 2.2246 > 1.2933 - 0.5110 = 0.7823")
for name, (q, e) in MODELS.items():
    print(f"   {name}:")
    print(f"      binding energy fixed at {BD}: opens at k = {weak_edge_fixed(q, e):.2f}")
    for zn, zs in ZS.items():
        print(f"      binding energy linear to zero at z* = {zs} ({zn}; slope a = {BD / (zs - 1):.2f} MeV): opens at k = {weak_edge_linear(q, e, zs):.2f}; the deuteron unbinds at k = {zs}")

print()
print("=== All edges in the vev multiplier k (alpha and the QCD scale fixed unless stated) ===")
rows = [
    ("hydrogen atom stable", "k > 0.39", "Damour-Donoghue 2008", "eps = 0.5 MeV"),
    ("hydrogen atom stable", f"k > {hydrogen_edge(*MODELS['M1 (Borsanyi central)']):.2f} to {hydrogen_edge(*MODELS['M2 (anchored)']):.2f}", "iteration 127", "eps = 1.00 (lattice, total splitting 1.52) and 0.87 (anchored to 1.2933)"),
    ("carbon made in stars", "k > 0.90", "Jeltema-Sher 1999", "4% drop of an averaged nucleon potential"),
    ("deuteron stable against weak decay", "k < 1.2 to 1.4", "Agrawal et al. 1997", "square well, one-boson exchange"),
    ("deuteron stable against weak decay", f"k < {min(weak_edge_linear(q, e, z) for q, e in MODELS.values() for z in ZS.values()):.2f} to {max(weak_edge_fixed(q, e) for q, e in MODELS.values()):.2f}", "this iteration, post hoc", "models of iteration 127; linear or fixed binding energy"),
    ("deuteron bound", "k < 1.33", "Golowich, quoted by Damour-Donoghue", "scalar coupling 5.2% lower"),
    ("deuteron bound", "k < 1.4 to 2.7", "Agrawal et al. 1997", "square well, one-boson exchange"),
    ("deuteron bound", "k < 2.4 to 2.7", "iteration 127", "lattice-based thresholds in the pion mass"),
    ("heavy nuclei bound", "k < 1.36 +- 0.14 (1.64 at 95%)", "Damour-Donoghue 2008", "scalar central potential weakens with the pion mass"),
    ("neutrons stable inside nuclei", "k < 5", "Agrawal et al. 1997", "n - p above 8 MeV"),
]
for r in rows:
    print("   " + " | ".join(r))
