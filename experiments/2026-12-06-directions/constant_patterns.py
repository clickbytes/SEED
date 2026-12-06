"""Three guesses about the constants, each turned into a test with a null model.

    1. "maybe the constants form some scalar"
    2. "maybe they have some distribution"
    3. "maybe if we number them 1, 2, 3, 4 something lines up"

usage:  python -I constant_patterns.py <path to NIST CODATA allascii.txt>

Lepton masses and the precision figures come from the CODATA file, which is
sourced. Quark masses and electroweak inputs are an UNVERIFIED COPY of
PDG-era central values in mixed renormalisation schemes; they are good enough
to show the shape of each test and not good enough to quote.
"""

from __future__ import annotations

import cmath
import math
import random
import re
import sys

random.seed(20261206)


# --------------------------------------------------------------------------
# data
# --------------------------------------------------------------------------

def parse_codata(path: str) -> list[dict]:
    rows, started = [], False
    with open(path, encoding="ascii", errors="replace") as handle:
        for line in handle:
            if line.startswith("-----"):
                started = True
                continue
            if not started or not line.strip():
                continue
            parts = re.split(r"\s{2,}", line.rstrip())
            if len(parts) < 3:
                continue
            exact = "exact" in parts[2]
            rows.append({
                "name": parts[0],
                "value": float(parts[1].replace(" ", "").replace("...", "")),
                "unc": 0.0 if exact else float(parts[2].replace(" ", "")),
                "exact": exact,
                "unit": parts[3] if len(parts) > 3 else "",
            })
    return rows


#: MeV. UNVERIFIED COPY, mixed schemes: u, d, s at 2 GeV (MS-bar); c, b at their
#: own mass (MS-bar); t from direct measurement.
QUARKS = {"u": 2.16, "d": 4.67, "s": 93.4, "c": 1270.0, "b": 4180.0, "t": 172690.0}

#: UNVERIFIED COPY, at the Z mass.
ALPHA_EM_INV_MZ, SIN2_THETA_W, ALPHA_S_MZ, M_Z = 127.95, 0.2312, 0.118, 91.19


def section(title: str) -> None:
    print("\n" + "=" * 76 + f"\n{title}\n" + "=" * 76)


# --------------------------------------------------------------------------
# guess 1: "the constants form some scalar"
# --------------------------------------------------------------------------

def guess_scalar(by_name: dict) -> None:
    section('GUESS 1 - "maybe the constants form some scalar"')
    from seed.buckingham import expected_group_count

    core = ["c", "G", "hbar", "k_B", "e", "epsilon_0", "m_e", "m_p"]
    more = core + ["h", "mu_0", "sigma_SB"]
    print(f"8 dimensional constants  {' '.join(core)}")
    print(f"  independent pure numbers they can form: {expected_group_count(core)}")
    print(f"11 constants (add h, mu_0, sigma_SB)")
    print(f"  independent pure numbers they can form: {expected_group_count(more)}")

    v = lambda n: by_name[n]["value"]
    c, G = v("speed of light in vacuum"), v("Newtonian constant of gravitation")
    hbar, h = v("reduced Planck constant"), v("Planck constant")
    kB, me = v("Boltzmann constant"), v("electron mass")
    eps0, mu0 = v("vacuum electric permittivity"), v("vacuum mag. permeability")
    sigma = v("Stefan-Boltzmann constant")

    print("\nthe three numbers that carry physics:")
    print(f"  alpha            = {v('fine-structure constant'):.10e}")
    print(f"  m_p / m_e        = {v('proton-electron mass ratio'):.9f}")
    print(f"  G m_e^2/(hbar c) = {G * me**2 / (hbar * c):.4e}")
    print("the three extra numbers are pure mathematics, i.e. the 'constants' were redundant:")
    print(f"  h / hbar                     = {h / hbar:.7f}   (2 pi      = {2 * math.pi:.7f})")
    print(f"  epsilon_0 mu_0 c^2           = {eps0 * mu0 * c**2:.7f}   (1, by construction)")
    print(f"  sigma_SB hbar^3 c^2 / k_B^4  = {sigma * hbar**3 * c**2 / kB**4:.7f}   (pi^2 / 60 = {math.pi**2 / 60:.7f})")
    print("\nk_B appears in none of the three physical numbers: with one temperature-carrying")
    print("constant there is nothing for it to cancel against. It converts kelvin to joules.")
    print("Span of the three physical numbers: 48 orders of magnitude. They do not 'form a scalar';")
    print("they ARE the scalars, and dimensional analysis cannot relate them to each other.")


def evidence_budget(by_name: dict) -> None:
    section("EVIDENCE BUDGET - how many bits each measured number can pay for")
    names = [
        "electron g factor",
        "proton-electron mass ratio",
        "inverse fine-structure constant",
        "muon-electron mass ratio",
        "neutron-proton mass ratio",
        "Newtonian constant of gravitation",
        "tau-electron mass ratio",
        "weak mixing angle",
    ]
    print(f"{'quantity':<36}{'value':>18}{'rel. uncertainty':>18}{'bits':>7}")
    for name in names:
        row = by_name[name]
        rel = row["unc"] / abs(row["value"])
        print(f"{name:<36}{row['value']:>18.10g}{rel:>18.1e}{math.log2(1 / rel):>7.1f}")
    print("\nA formula that costs more bits to write down than the number has in measured")
    print("precision can never be confirmed by that number. G and m_tau can pay for about")
    print("four tokens of formula; alpha and m_p/m_e for about eight.")
    print("The electron g factor is the positive example: its 40+ bits ARE explained, by")
    print("QED, from alpha alone (Schwinger's alpha/2pi and four more orders).")


# --------------------------------------------------------------------------
# guess 2: "they have some distribution"
# --------------------------------------------------------------------------

BENFORD = [math.log10(1 + 1 / d) for d in range(1, 10)]


def first_digit(x: float) -> int:
    return int(("%.15e" % abs(x))[0])


def chi2_sf(x: float, dof: int = 8) -> float:
    """Survival function of chi-square for even dof (closed form)."""
    m, half = dof // 2, x / 2
    return math.exp(-half) * sum(half**i / math.factorial(i) for i in range(m))


def digit_test(values: list[float]) -> tuple[list[int], float, float, float, float]:
    counts = [0] * 9
    for value in values:
        counts[first_digit(value) - 1] += 1
    n = len(values)
    chi_b = sum((counts[i] - n * BENFORD[i]) ** 2 / (n * BENFORD[i]) for i in range(9))
    chi_u = sum((counts[i] - n / 9) ** 2 / (n / 9) for i in range(9))
    return counts, chi_b, chi2_sf(chi_b), chi_u, chi2_sf(chi_u)


def guess_distribution_benford(rows: list[dict]) -> None:
    section('GUESS 2a - "maybe they have a distribution": leading digits (Benford)')
    everything = [r["value"] for r in rows if r["value"] != 0]
    pure = [r["value"] for r in rows if r["unit"] == "" and r["value"] != 0]
    seen, distinct = set(), []
    for r in rows:
        mantissa = ("%.5e" % abs(r["value"]))[:7]
        if mantissa not in seen and r["value"] != 0:
            seen.add(mantissa)
            distinct.append(r["value"])
    dimensional = [r["value"] for r in rows if r["unit"] != "" and r["value"] != 0]

    print("expected by Benford:  " + "  ".join(f"{100 * p:4.1f}" for p in BENFORD) + "   (% for digit 1..9)")
    for label, values in (
        ("all CODATA rows", everything),
        ("distinct mantissas", distinct),
        ("dimensionless rows only", pure),
    ):
        counts, chi_b, p_b, chi_u, p_u = digit_test(values)
        n = len(values)
        print(f"\n{label}  (n = {n})")
        print("  observed:           " + "  ".join(f"{100 * k / n:4.1f}" for k in counts))
        print(f"  vs Benford  chi2 = {chi_b:6.2f}  p = {p_b:.3f}")
        print(f"  vs uniform  chi2 = {chi_u:6.2f}  p = {p_u:.2e}")

    print(f"\nchange of units: dimensional rows (n = {len(dimensional)}) multiplied by an arbitrary factor")
    print(f"  {'factor':>8}  {'chi2 vs Benford':>16}  {'chi2 vs uniform':>16}")
    chis = []
    for factor in (1.0, 2.0, 3.0, 5.0, 7.3, math.pi, 31.6):
        _, chi_b, _, chi_u, _ = digit_test([v * factor for v in dimensional])
        chis.append(chi_b)
        print(f"  {factor:8.2f}  {chi_b:16.2f}  {chi_u:16.2f}")
    print(f"  (chi2 at p = 0.05 with 8 degrees of freedom: 15.51; median here: {sorted(chis)[len(chis) // 2]:.2f})")

    print("\nThe table is close to Benford and nowhere near uniform, and it stays that way")
    print("under arbitrary changes of units, though not perfectly: some factors push chi2")
    print("past the 5% line. The rows are also not independent (one constant appears in")
    print("several units), so these p-values flatter the fit. What the result does show is")
    print("numbers spread over many decades with no preferred scale -- a fact about units")
    print("and conversions. It carries no information about a hidden seed.")


def log_uniformity(masses: list[float], trials: int = 40000) -> tuple[float, float]:
    """KS distance of the interior points from log-uniform, with a Monte Carlo p."""
    def ks(points: list[float]) -> float:
        xs = sorted(points)
        lo, hi = xs[0], xs[-1]
        inner = [(x - lo) / (hi - lo) for x in xs[1:-1]]
        n = len(inner)
        return max(max((i + 1) / n - u, u - i / n) for i, u in enumerate(inner))

    logs = [math.log(m) for m in masses]
    observed = ks(logs)
    n = len(logs)
    hits = sum(ks([random.random() for _ in range(n)]) >= observed for _ in range(trials))
    return observed, hits / trials


def gap_regularity(masses: list[float], trials: int = 40000) -> tuple[float, float, float]:
    """Coefficient of variation of the log-gaps; p for 'more regular' and 'more clumped'."""
    def cv(points: list[float]) -> float:
        xs = sorted(points)
        gaps = [b - a for a, b in zip(xs, xs[1:])]
        mean = sum(gaps) / len(gaps)
        return math.sqrt(sum((g - mean) ** 2 for g in gaps) / len(gaps)) / mean

    logs = [math.log(m) for m in masses]
    observed = cv(logs)
    sims = [cv([random.random() for _ in logs]) for _ in range(trials)]
    return (observed,
            sum(s <= observed for s in sims) / trials,
            sum(s >= observed for s in sims) / trials)


def guess_distribution_masses(fermions: dict) -> None:
    section('GUESS 2b - "maybe they have a distribution": the nine charged-fermion masses')
    ordered = sorted(fermions.items(), key=lambda kv: kv[1])
    print("sorted by mass (MeV), with the step to the next one:")
    for (name, mass), nxt in zip(ordered, ordered[1:] + [(None, None)]):
        step = f"x {nxt[1] / mass:8.2f}" if nxt[0] else ""
        print(f"  {name:<4}{mass:>12.4f}   log10 = {math.log10(mass):6.2f}   {step}")
    span = math.log10(ordered[-1][1] / ordered[0][1])
    ks, p = log_uniformity(list(fermions.values()))
    print(f"\nspan: {span:.2f} decades")
    print(f"log-uniform ('scale-invariant random draw') null:  KS = {ks:.3f},  p = {p:.2f}")
    print("  -> not rejected. The masses look like nine random draws on a logarithmic scale.")
    print("     With nine points this test is weak: it cannot rule a pattern out either.")


# --------------------------------------------------------------------------
# guess 3: "number them 1, 2, 3, 4"
# --------------------------------------------------------------------------

def koide(m1: float, m2: float, m3: float) -> float:
    return (m1 + m2 + m3) / (math.sqrt(m1) + math.sqrt(m2) + math.sqrt(m3)) ** 2


def koide_angle(m1: float, m2: float, m3: float) -> tuple[float, float]:
    """sqrt(m_n) = M (1 + A cos(delta + 2 pi n / 3)); returns (A, delta)."""
    roots = [math.sqrt(m) for m in (m1, m2, m3)]
    mean = sum(roots) / 3
    z = (2 / 3) * sum(s * cmath.exp(-2j * math.pi * n / 3) for n, s in enumerate(roots))
    amplitude = abs(z) / mean
    xs = [(s / mean - 1) / amplitude for s in roots]
    cos3 = max(-1.0, min(1.0, 4 * xs[0] * xs[1] * xs[2]))
    return amplitude, math.acos(cos3) / 3


def guess_ordinal(fermions: dict, leptons: dict, tau_unc: float) -> None:
    section('GUESS 3 - "number them 1, 2, 3 and see if something lines up"')

    # 3a: is the ladder evenly spaced?
    cv, p_regular, p_clumped = gap_regularity(list(fermions.values()))
    print("3a. all nine masses as rungs 1..9 of one ladder")
    print(f"    spread of the log-steps (CV) = {cv:.2f};  random ladders are this regular or")
    print(f"    more in {100 * p_regular:.0f}% of cases, this irregular or more in {100 * p_clumped:.0f}%.")
    print("    -> no even spacing: rung number does not predict mass.")

    # 3b: geometric progression inside each family (generation index n = 1, 2, 3)
    print("\n3b. generation number n = 1, 2, 3 inside each family: is m_n = m_1 * r^(n-1)?")
    print("    a geometric sequence needs m_2^2 / (m_1 m_3) = 1")
    families = {
        "charged leptons (e, mu, tau)": [leptons["e"], leptons["mu"], leptons["tau"]],
        "up-type quarks (u, c, t)": [QUARKS["u"], QUARKS["c"], QUARKS["t"]],
        "down-type quarks (d, s, b)": [QUARKS["d"], QUARKS["s"], QUARKS["b"]],
    }
    for name, (a, b, c3) in families.items():
        print(f"    {name:<30} m2/m1 = {b / a:8.1f}   m3/m2 = {c3 / b:7.1f}   "
              f"m2^2/(m1 m3) = {b * b / (a * c3):6.2f}")
    print("    -> none is geometric; the three families do not even share a ratio.")

    # 3c: Koide
    print("\n3c. Koide's relation: Q = (m1 + m2 + m3) / (sqrt(m1) + sqrt(m2) + sqrt(m3))^2")
    e, mu, tau = leptons["e"], leptons["mu"], leptons["tau"]
    q = koide(e, mu, tau)
    q_hi, q_lo = koide(e, mu, tau + tau_unc), koide(e, mu, tau - tau_unc)
    q_err = abs(q_hi - q_lo) / 2
    amp, delta = koide_angle(e, mu, tau)
    d_hi = koide_angle(e, mu, tau + tau_unc)[1]
    d_lo = koide_angle(e, mu, tau - tau_unc)[1]
    d_err = abs(d_hi - d_lo) / 2
    s = math.sqrt(e) + math.sqrt(mu)
    tau_pred = (2 * s + math.sqrt(6 * s * s - 3 * (e + mu))) ** 2
    print(f"    charged leptons:  Q = {q:.7f} +- {q_err:.7f}     2/3 = {2 / 3:.7f}")
    print(f"                      (Q - 2/3) / sigma = {(q - 2 / 3) / q_err:+.2f}")
    print(f"    equivalently  sqrt(m_n) = M (1 + A cos(delta + 2 pi n / 3)),  n = 1, 2, 3")
    print(f"                      A = {amp:.6f}   (sqrt 2 = {math.sqrt(2):.6f})")
    print(f"                      delta = {delta:.6f} +- {d_err:.6f}   (2/9 = {2 / 9:.6f})")
    print(f"    tau mass predicted from e and mu alone: {tau_pred:.3f} MeV;"
          f"  measured {tau:.2f} +- {tau_unc:.2f}"
          f"  ({(tau_pred - tau) / tau_unc:+.1f} sigma)")
    print("    the same formula on other triplets (quark masses: unverified, mixed schemes):")
    for label, trio in (
        ("u, c, t", ("u", "c", "t")),
        ("d, s, b", ("d", "s", "b")),
        ("c, b, t", ("c", "b", "t")),
        ("u, d, s", ("u", "d", "s")),
        ("s, c, b", ("s", "c", "b")),
    ):
        print(f"      {label:<8} Q = {koide(*(QUARKS[k] for k in trio)):.4f}")

    # chance level of Q = 2/3 for a random triplet
    span = math.log(fermions["t"] / fermions["e"])
    window, trials, inside = 0.01, 400000, 0
    for _ in range(trials):
        trio = [math.exp(random.random() * span) for _ in range(3)]
        inside += abs(koide(*trio) - 2 / 3) < window
    density = inside / trials / (2 * window)
    tolerance = max(abs(q - 2 / 3), q_err)
    p_single = density * 2 * tolerance
    print(f"\n    chance that a random log-uniform triplet lands this close to 2/3:  {p_single:.1e}")
    print("    look-elsewhere: that is for ONE formula and ONE target value. A search that")
    print("    would also have accepted 1/2, 3/4, 3/5 ... and a few hundred other simple")
    print(f"    symmetric formulas has roughly 10^3 tries: post-trial chance ~ {min(1.0, p_single * 1e3):.0e}.")
    print("    What sets Koide apart is not the fit but that it PREDICTED m_tau in 1981,")
    print("    when the measured value was 1784 MeV, and the measurement moved to it.")

    # 3d: integer powers of one small number (Froggatt-Nielsen style)
    print("\n3d. are all masses integer powers of one small number?  m_i / m_t = eps^(n_i)")

    def lattice_misfit(masses: list[float]) -> tuple[float, float]:
        top = max(masses)
        logs = [math.log(m / top) for m in masses if m != top]
        best, best_eps = 9.0, 0.0
        eps = 0.05
        while eps <= 0.5:
            le = math.log(eps)
            miss = math.sqrt(sum((x / le - round(x / le)) ** 2 for x in logs) / len(logs))
            if miss < best:
                best, best_eps = miss, eps
            eps += 0.002
        return best, best_eps

    observed, eps = lattice_misfit(list(fermions.values()))
    top = max(fermions.values())
    powers = {k: math.log(v / top) / math.log(eps) for k, v in fermions.items()}
    trials = 1500
    better = 0
    for _ in range(trials):
        fake = [math.exp(random.random() * span) for _ in fermions]
        better += lattice_misfit(fake)[0] <= observed
    print(f"    best eps = {eps:.3f}, rms distance of the exponents from integers = {observed:.3f}")
    print("    exponents: " + "  ".join(f"{k}:{v:.2f}" for k, v in sorted(powers.items(), key=lambda kv: kv[1])))
    print(f"    random mass sets do at least this well, after the same scan over eps, in "
          f"{100 * better / trials:.0f}% of cases")
    print("    -> no integer lattice. (Uniformly random exponents would give rms 0.289.)")


# --------------------------------------------------------------------------
# what the list above was missing: the numbers move with energy
# --------------------------------------------------------------------------

def running_couplings() -> None:
    section("NOT A GUESS, A KNOWN FACT - the coupling 'constants' depend on energy")
    a1 = (3 / 5) * (1 - SIN2_THETA_W) * ALPHA_EM_INV_MZ
    a2 = SIN2_THETA_W * ALPHA_EM_INV_MZ
    a3 = 1 / ALPHA_S_MZ
    models = {
        "Standard Model": (41 / 10, -19 / 6, -7.0),
        "supersymmetric (MSSM, from M_Z for simplicity)": (33 / 5, 1.0, -3.0),
    }
    for label, betas in models.items():
        print(f"\n{label}: one-loop 1/alpha_i at energy mu")
        print(f"  {'mu (GeV)':>10}  {'1/a1':>7}  {'1/a2':>7}  {'1/a3':>7}  {'spread':>7}")
        best = (9e9, 0.0)
        for exponent in range(2, 19, 2):
            mu = 10.0**exponent
            t = math.log(mu / M_Z)
            inv = [a - b / (2 * math.pi) * t for a, b in zip((a1, a2, a3), betas)]
            spread = max(inv) - min(inv)
            best = min(best, (spread, mu))
            print(f"  {'1e' + str(exponent):>10}  {inv[0]:7.2f}  {inv[1]:7.2f}  {inv[2]:7.2f}  {spread:7.2f}")
    print("\nAt laboratory energies the three force strengths are 1/59, 1/30 and 1/8.5.")
    print("Followed up in energy they converge: to within a few units in the Standard Model")
    print("and to a single point (~1/24 near 2e16 GeV) with supersymmetric particle content.")
    print("This is the one place where 'several constants from one' has quantitative support,")
    print("and it only shows up when the constants are treated as functions, not numbers.")


def main(path: str) -> None:
    rows = parse_codata(path)
    by_name = {r["name"]: r for r in rows}
    leptons = {
        "e": by_name["electron mass energy equivalent in MeV"]["value"],
        "mu": by_name["muon mass energy equivalent in MeV"]["value"],
        "tau": by_name["tau energy equivalent"]["value"],
    }
    tau_unc = by_name["tau energy equivalent"]["unc"]
    fermions = {**leptons, **QUARKS}

    print(f"CODATA rows parsed: {len(rows)}  ({sum(r['exact'] for r in rows)} exact, "
          f"{sum(r['unit'] == '' for r in rows)} dimensionless)")
    guess_scalar(by_name)
    evidence_budget(by_name)
    guess_distribution_benford(rows)
    guess_distribution_masses(fermions)
    guess_ordinal(fermions, leptons, tau_unc)
    running_couplings()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
