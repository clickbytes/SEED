"""Iteration 155: bit budget of the candidate SEED-10 form (SEED-05 + SEED-09 + SEED-07).
Plan: docs/iterations/iter-155.md (rule, ranges and family counts fixed before this script was written). stdlib only."""
from __future__ import annotations

import math


def bits(x, s_meas, mu, s_pred, R):
    s = math.hypot(s_meas, s_pred)
    phi = math.exp(-0.5 * ((x - mu) / s) ** 2) / (s * math.sqrt(2 * math.pi))
    return math.log2(R * phi)


lg = math.log2
COMBO = lg(math.comb(9, 3))

print("== lambda = 0 at M_Pl: top mass (R = 150 GeV, family 8) ==")
lam = {}
for name, x, s in [("A", 172.57, 0.58), ("B", 172.52, 0.60), ("C", 172.4, 0.7)]:
    b = bits(x, s, 170.97, 0.48, 150.0)
    lam[name] = b
    print(f"   {name}: measured {x} +- {s}: {b:+.2f} bits; net of the family {b - lg(8):+.2f}")

print("== inflation, n_s (R = 0.2, families 74 and 193) ==")
mu_ns = (1 - 2 / 50 + 1 - 2 / 60) / 2
sp_ns = ((1 - 2 / 60) - (1 - 2 / 50)) / math.sqrt(12)
print(f"   prediction: N uniform in [50, 60]: {mu_ns:.4f} +- {sp_ns:.4f}")
inf = {}
for name, x, s in [("Planck 2018", 0.9649, 0.0042), ("Planck+ACT+DESI 2025", 0.9743, 0.0034)]:
    b = bits(x, s, mu_ns, sp_ns, 0.2)
    inf[name] = b
    print(f"   {name}: {x} +- {s}: {b:+.2f} bits; net of the family {b - lg(74):+.2f} (74) / {b - lg(193):+.2f} (193)")

print("== modulus tau, sin2 theta23 and delta/pi (R = 1 and 2; families 100 and 1000) ==")
tau = {}
for name, s23, d, ms23, md in [("model 1 (inverted)", (0.578, 0.004), (1.529, 0.003), (0.56, 0.03), (1.52, 0.14)),
                               ("model 2 (normal)", (0.457, 0.005), (1.437, 0.008), (0.55, 0.03), (1.32, 0.19))]:
    b1 = bits(ms23[0], ms23[1], s23[0], s23[1], 1.0)
    b2 = bits(md[0], md[1], d[0], d[1], 2.0)
    tau[name] = b1 + b2
    print(f"   {name}: theta23 {b1:+.2f}, delta {b2:+.2f}, sum {b1 + b2:+.2f}; net {b1 + b2 - lg(100):+.2f} (100) / {b1 + b2 - lg(1000):+.2f} (1000)")

best = max(lam.values()) - lg(8) + max(inf.values()) - lg(74) + max(tau.values()) - lg(100) - COMBO
worst = min(lam.values()) - lg(8) + min(inf.values()) - lg(193) + min(tau.values()) - lg(1000) - COMBO
print(f"\n== candidate SEED-10: choice of three families after seeing them: -{COMBO:.2f} bits ==")
print(f"   net, best case: {best:+.2f} bits; worst case: {worst:+.2f} bits")
print(f"   without the combination charge: best {best + COMBO:+.2f}, worst {worst + COMBO:+.2f}")
print("   reading (registered):", "condition 1 met (> 10 bits)" if best > 10 else ("positive, below the bar" if best > 0 else "does not pay for its choices (best case below 0)"))

print("\n== described, not gated: bits each sealed row would earn if the coming measurement lands on its centre ==")
rows = 11
fut = [("E1 top mass, threshold scan +- 0.1 GeV", bits(170.97, 0.1, 170.97, 0.48, 150.0)),
       ("E9/E10 r, ln r +- 0.3, prior ln r uniform over 1e-4 to 0.1", bits(0.0, 0.3, 0.0, math.log(0.0048 / 0.0033) / math.sqrt(12), math.log(1000))),
       ("E8 delta inside one 35-degree window, measured +- 15 degrees, prior 360", bits(22.5, 15.0, 22.5, 35 / math.sqrt(12), 360.0))]
tot = 0.0
for n, b in fut:
    tot += b
    print(f"   {n}: {b:+.2f} bits")
print(f"   sum {tot:+.2f} bits; charged log2({rows} sealed rows) = {lg(rows):.2f}; net {tot - lg(rows):+.2f}")
