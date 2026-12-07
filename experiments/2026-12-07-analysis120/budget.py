"""Evidence budget of the 33 free inputs: how long a formula could each one confirm?

Descriptive, written for docs/analysis-120.md; not a gate. Chance model: the median best relative error e_K of the
numerology meter on random targets (K leaves), measured in iteration 107 for K = 4, 5, 6 and here for K = 1..4.
P(a random target is matched within 3u by a formula of <= K leaves) = 1 - exp(-ln2 * 3u / e_K).
"""
import math, random, statistics, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from seed import meter

rng = random.Random(20261207)
targets = [math.exp(rng.uniform(math.log(1.2), math.log(5000))) for _ in range(200)]   # range of iteration 107
levels = meter.enumerate_levels(targets, 4)
pool, eK = [], {}
for K in range(1, 5):
    pool.extend(v for v, _ in levels[K]); pool.sort()
    eK[K] = statistics.median(meter._nearest(pool, t)[0] for t in targets)
gpu = {4: 8.6e-6, 5: 2.4e-7, 6: 4.7e-9}                    # iteration 107, output-chance.txt
print("median best chance error e_K (CPU here | GPU iteration 107):")
for K in range(1, 5): print(f"  K = {K}: {eK[K]:.2e}" + (f" | {gpu[K]:.1e}" if K in gpu else ""))
cpu4 = eK[4]; eK.update(gpu)                                # GPU sample for K = 4..6 (one target sample); CPU for K = 1..3
print(f"  (K = 4 differs between the two target samples by a factor {cpu4 / gpu[4]:.1f}: the sampling spread of this estimate)")
ratio = math.sqrt(gpu[4] / gpu[6])                          # per-leaf factor at the top of the measured range
eK[7] = eK[6] / ratio; eK[8] = eK[7] / ratio                # extrapolated, labelled so
p_match = lambda u, K: 1 - math.exp(-math.log(2) * 3 * u / eK[K])
print("\ncheck of the chance model against iteration 107 (measured fraction in brackets):")
for u, K, m in ((1e-6, 4, 0.18), (1e-8, 5, 0.12), (1e-8, 6, 0.98), (1e-10, 6, 0.04), (1e-11, 6, 0.01)):
    print(f"  u = {u:.0e}, K = {K}: model {p_match(u, K):.2f} [{m:.2f}]")
print("\nlargest relative uncertainty at which a K-leaf match is still below 5% by chance:")
umax = {K: -math.log(0.95) * eK[K] / (3 * math.log(2)) for K in eK}
for K in sorted(umax): print(f"  K = {K}: u < {umax[K]:.1e}" + ("   (extrapolated)" if K > 6 else ""))
print(f"  per-leaf factor at K = 4..6: {ratio:.0f}x in precision, {math.log2(ratio):.1f} bits")

# name, relative uncertainty, source tag. (c) CODATA 2022 in data/, (p) data/pdg-2024, (k) data/cosmology, (m) memory
inputs = [
 ("alpha", 1.6e-10, "c"), ("y_e = sqrt2 m_e / v (limited by G_F)", 5.1e-7 / 2, "m"), ("sin^2 theta_W (MS-bar fit)", 0.00004 / 0.23129, "p"),
 ("alpha_s(M_Z)", 0.0009 / 0.1180, "p"), ("m_mu/m_e", 2.2e-8, "c"),
 ("m_tau/m_e", 0.12 / 1776.86, "c"), ("m_u", 0.07, "m"), ("m_d", 0.07, "m"), ("m_s", 0.08, "m"), ("m_c", 0.02, "m"),
 ("m_b", 0.01, "m"), ("m_t", 0.002, "m"), ("CKM s12", 0.00068 / 0.22501, "m"), ("CKM s23", 0.00079 / 0.04183, "m"),
 ("CKM s13", 0.00009 / 0.003732, "m"), ("CKM delta", 0.026 / 1.147, "m"), ("m_H / v", 0.11 / 125.20, "m"),
 ("theta_QCD", None, "bound"), ("m_nu lightest", None, "unknown"), ("Delta m^2_21", 0.19 / 7.49, "m"),
 ("Delta m^2_31", 0.020 / 2.513, "m"), ("PMNS s12^2", 0.012 / 0.307, "m"), ("PMNS s23^2", 0.03 / 0.56, "m"),
 ("PMNS s13^2", 0.0006 / 0.02195, "m"), ("PMNS delta", 0.2, "m"), ("v / M_Planck (limited by G)", 2.2e-5 / 2, "c"), ("Lambda (rho_Lambda)", 0.02, "m"),
 ("Omega_b h^2", 0.00015 / 0.02237, "k"), ("Omega_c h^2", 0.0012 / 0.1200, "k"), ("tau (optical depth)", 0.007 / 0.054, "m"),
 ("A_s", 0.014, "m"), ("n_s", 0.004 / 0.965, "m"),
]
def kmax(u): return max([K for K in range(1, 9) if u < umax[K]], default=0)
print(f"\n{len(inputs)} pure numbers (33 inputs less the mass used as the unit): relative uncertainty, bits = log2(1/u), longest formula (leaves) confirmable at 5% chance")
tot = 0; hist = {}
for nm, u, src in sorted(inputs, key=lambda t: (t[1] is None, t[1] or 0)):
    if u is None: print(f"  {nm:38s} {'-':>9}  {'-':>5}  K = -   ({src})"); hist["none"] = hist.get("none", 0) + 1; continue
    b = math.log2(1 / u); tot += b; k = kmax(u); hist[k] = hist.get(k, 0) + 1
    print(f"  {nm:38s} {u:9.1e}  {b:5.1f}  K = {k}   ({src})")
print(f"\ntotal bits in the measured inputs: {tot:.0f}; histogram of the longest confirmable formula: {dict(sorted(hist.items(), key=lambda kv: str(kv[0])))}")
flav = [u for nm, u, _ in inputs if u and any(s in nm for s in ("m_u", "m_d", "m_s", "m_c", "m_b", "m_t", "CKM", "PMNS", "Delta", "m_tau", "m_mu")) and "y_e" not in nm]
print(f"bits in the flavour sector (masses beyond the electron, mixing, splittings): {sum(math.log2(1/u) for u in flav):.0f} over {len(flav)} numbers; "
      f"quark masses and mixing alone: {sum(math.log2(1/u) for nm, u, _ in inputs if u and (nm[:3] in ('m_u','m_d','m_s','m_c','m_b','m_t') or 'CKM' in nm)):.0f} over 10")
print(f"cost of a formula in the meter's own code: (2K - 1) x {meter.BITS_PER_TOKEN:.0f} bits: " + ", ".join(f"K={K}: {(2*K-1)*meter.BITS_PER_TOKEN:.0f}" for K in range(1, 7)))

# Koide: what m_tau precision would decide it
me, mmu, mtau, utau = 0.51099895069, 105.6583755, 1776.86, 0.12           # CODATA 2022 (MeV)
f = lambda mt: (me + mmu + mt) / (math.sqrt(me) + math.sqrt(mmu) + math.sqrt(mt)) ** 2 - 2 / 3
lo, hi = 1700.0, 1850.0
for _ in range(200):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0: hi = mid
    else: lo = mid
pred = (lo + hi) / 2
print(f"\nKoide prediction of m_tau from m_e and m_mu: {pred:.4f} MeV; CODATA 2022: {mtau} +- {utau} ({(mtau - pred)/utau:+.2f} sigma); "
      f"PDG 2024 average 1776.93 +- 0.09 (memory): {(1776.93 - pred)/0.09:+.2f} sigma")
print(f"  the prediction's own uncertainty from m_mu and m_e is below 1e-4 MeV; a measurement to +-0.02 MeV would test it at 1e-5")
