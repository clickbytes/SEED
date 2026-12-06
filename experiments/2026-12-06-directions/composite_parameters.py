"""What if the parameters are components of other, deeper ones?

A composition hypothesis has content only if it has FEWER inputs than the
numbers it explains. Every output beyond the inputs is a relation that can be
checked. This script counts and checks such relations, layer by layer, from
the established to the speculative.

usage:  python -I composite_parameters.py <path to NIST CODATA allascii.txt>

Sourced from the CODATA file: alpha, G_F, the W/Z mass ratio, the atomic
constants. UNVERIFIED COPY of literature values (labelled where used): M_Z,
m_t, the running of alpha, alpha_s, sin^2(theta_W) in the MS-bar scheme,
|V_us|, quark masses, the full Standard Model prediction for M_W.
"""

from __future__ import annotations

import math
import re
import sys


def parse_codata(path: str) -> dict:
    rows, started = {}, False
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
            rows[parts[0]] = (
                float(parts[1].replace(" ", "").replace("...", "")),
                0.0 if exact else float(parts[2].replace(" ", "")),
            )
    return rows


# UNVERIFIED COPY of literature values ------------------------------------
M_Z = 91.1876                 # GeV
M_TOP, M_TOP_UNC = 172.69, 0.30
DELTA_ALPHA = 0.0590          # shift of alpha between zero energy and M_Z (on-shell)
ALPHA_INV_MZ_MSBAR = 127.95   # 1/alpha at M_Z, MS-bar
ALPHA_S = 0.118
SIN2_MSBAR, SIN2_MSBAR_UNC = 0.23122, 0.00004
MW_FULL_SM, MW_FULL_SM_UNC = 80.357, 0.006   # full Standard Model calculation
V_US, V_US_UNC = 0.2243, 0.0008
M_D, M_S = 4.67, 93.4         # MeV, MS-bar at 2 GeV
FERMIONS_GEV = {"e": 0.51099895e-3, "mu": 0.1056583755, "tau": 1.77686,
                "u": 2.16e-3, "d": 4.67e-3, "s": 93.4e-3,
                "c": 1.27, "b": 4.18, "t": 172.69}
M_HIGGS = 125.25


def section(title: str) -> None:
    print("\n" + "=" * 78 + f"\n{title}\n" + "=" * 78)


def layer_atomic(c: dict) -> None:
    section("LAYER 1 (established) - atomic constants are compositions of alpha and m_e")
    alpha = c["fine-structure constant"][0]
    me, cc = c["electron mass"][0], c["speed of light in vacuum"][0]
    h = c["Planck constant"][0]
    hbar = h / (2 * math.pi)        # the table prints hbar truncated
    checks = [
        ("Rydberg constant", alpha**2 * me * cc / (2 * h), "alpha^2 m_e c / (2 h)"),
        ("Bohr radius", hbar / (me * cc * alpha), "hbar / (m_e c alpha)"),
        ("Hartree energy", alpha**2 * me * cc**2, "alpha^2 m_e c^2"),
        ("classical electron radius", alpha * hbar / (me * cc), "alpha hbar / (m_e c)"),
        ("Compton wavelength", h / (me * cc), "h / (m_e c)"),
    ]
    print(f"{'once a separate constant':<28}{'composition':<24}{'listed':>16}{'composed':>16}{'rel. diff':>11}")
    for name, value, formula in checks:
        listed = c[name][0]
        print(f"{name:<28}{formula:<24}{listed:>16.9e}{value:>16.9e}{abs(value / listed - 1):>11.0e}")
    print("\nFive 'constants', two inputs (alpha, m_e) plus unit conversions. Within the CODATA")
    print("table these agree by construction; the experimental test is hydrogen spectroscopy,")
    print(f"which fixes the Rydberg constant to {c['Rydberg constant'][1] / c['Rydberg constant'][0]:.1e}.")


def layer_projection() -> None:
    section("LAYER 2 (established) - the electric charge is literally a component")
    alpha = 1 / ALPHA_INV_MZ_MSBAR
    s2 = SIN2_MSBAR
    g = math.sqrt(4 * math.pi * alpha / s2)
    gp = math.sqrt(4 * math.pi * alpha / (1 - s2))
    theta = math.degrees(math.atan2(gp, g))
    e = g * gp / math.hypot(g, gp)
    print("In the Standard Model the photon is a mixture of two deeper fields, with two")
    print("deeper charges g and g'. The electric charge is what is left after the mixing:")
    print(f"    g  = {g:.4f}      g' = {gp:.4f}      mixing angle = {theta:.2f} degrees")
    print(f"    e  = g * sin(angle) = {g * math.sin(math.radians(theta)):.4f}"
          f"   (same as g g'/sqrt(g^2 + g'^2) = {e:.4f})")
    print(f"    1/alpha = 1/alpha_2 + 1/alpha_Y :  {s2 / alpha:.2f} + {(1 - s2) / alpha:.2f} = {1 / alpha:.2f}")
    print("\nSo the best-known constant in physics is a projection of one number through an")
    print("angle. This is a restatement, not yet a test: two inputs (g, g') replace two")
    print("numbers (alpha, angle). The test is the next layer, where the same two inputs")
    print("must also give the masses.")


def layer_electroweak(c: dict) -> None:
    section("LAYER 3 (established, tested) - the W mass from three other numbers")
    alpha = c["fine-structure constant"][0]
    gf = c["Fermi coupling constant"][0]
    ratio_meas, ratio_unc = c["W to Z mass ratio"]
    base = math.pi * alpha / (math.sqrt(2) * gf * M_Z**2)

    def solve(delta_r: float) -> float:
        """M_W / M_Z from x (1 - x) = base / (1 - delta_r), x = (M_W / M_Z)^2."""
        return math.sqrt((1 + math.sqrt(1 - 4 * base / (1 - delta_r))) / 2)

    tree = solve(0.0)
    run = solve(DELTA_ALPHA)
    x = run**2
    drho = 3 * gf * M_TOP**2 / (8 * math.sqrt(2) * math.pi**2)
    top = solve(DELTA_ALPHA - x / (1 - x) * drho)

    print("inputs: alpha, the Fermi constant G_F, the Z mass. If W, Z and the photon are")
    print("components of one structure, the W mass is not free:")
    print(f"\n  {'level of the calculation':<46}{'M_W/M_Z':>9}{'M_W (GeV)':>11}{'off by':>9}")
    for label, r in (
        ("composition alone", tree),
        ("+ alpha taken at the right energy", run),
        ("+ the top quark's quantum correction", top),
    ):
        print(f"  {label:<46}{r:>9.5f}{r * M_Z:>11.3f}{100 * (r / ratio_meas - 1):>+8.2f}%")
    full = MW_FULL_SM / M_Z
    print(f"  {'full calculation (literature)':<46}{full:>9.5f}{MW_FULL_SM:>11.3f}"
          f"{100 * (full / ratio_meas - 1):>+8.2f}%")
    print(f"  {'measured (CODATA 2022)':<46}{ratio_meas:>9.5f}{ratio_meas * M_Z:>11.3f}"
          f"   +-{100 * ratio_unc / ratio_meas:.2f}%")
    print("\nThe bare composition is right to under 1%. The remainder is not noise: it")
    print("depends on the top-quark mass, and in the early 1990s that dependence was used")
    print("to predict the top near 175 GeV before it was found there. A composition that")
    print("fails slightly, in a structured way, pointed at a missing piece.")


def layer_unification() -> None:
    section("LAYER 4 (hypothesis) - three couplings as components of one")
    x = (1 / ALPHA_INV_MZ_MSBAR) / ALPHA_S
    print("If the three force strengths are one number seen at low energy, then given two")
    print("of them the third is fixed. Written as a prediction for the mixing angle:")
    print("    sin^2(theta_W) = (3/5 + r * alpha/alpha_s) / (8/5 + r),  r set by particle content")
    print(f"\n  {'particle content':<34}{'r':>8}{'predicted':>11}{'measured':>10}{'off by':>9}")
    for label, betas in (
        ("Standard Model", (41 / 10, -19 / 6, -7.0)),
        ("with supersymmetric partners", (33 / 5, 1.0, -3.0)),
    ):
        r = (betas[0] - betas[1]) / (betas[1] - betas[2])
        pred = (3 / 5 + r * x) / (8 / 5 + r)
        print(f"  {label:<34}{r:>8.3f}{pred:>11.4f}{SIN2_MSBAR:>10.4f}{100 * (pred / SIN2_MSBAR - 1):>+8.1f}%")
    print("\nOne-loop only; higher orders move the prediction by about one percent.")
    print("Three numbers from two: one relation. It fails by 10% with the known particles and")
    print("holds at the percent level with supersymmetric ones -- which have not been found,")
    print("and the proton decay such models predict has not been seen either.")


def layer_masses(c: dict) -> None:
    section("LAYER 5 (established, but no reduction) - every mass as a share of one scale")
    gf = c["Fermi coupling constant"][0]
    v = (math.sqrt(2) * gf) ** -0.5
    print(f"one scale:  v = (sqrt(2) G_F)^(-1/2) = {v:.2f} GeV")
    print(f"each fermion mass = y * v / sqrt(2), with y a pure number:\n")
    for name, mass in sorted(FERMIONS_GEV.items(), key=lambda kv: kv[1]):
        y = math.sqrt(2) * mass / v
        print(f"    {name:<4} m = {mass:>12.6g} GeV    y = {y:.3e}")
    y_top = math.sqrt(2) * M_TOP / v
    y_unc = math.sqrt(2) * M_TOP_UNC / v
    print(f"\n    top: y = {y_top:.4f} +- {y_unc:.4f}   "
          f"(a tempting 1; it is {(1 - y_top) / y_unc:.1f} standard uncertainties away)")
    print("         (with the directly measured top mass; other mass definitions give 0.93-0.94)")
    print(f"    Higgs self-coupling: lambda = m_H^2 / (2 v^2) = {M_HIGGS**2 / (2 * v**2):.4f}")
    print("\nNine masses become nine pure numbers and one shared scale: nothing is saved.")
    print("This layer is a relabelling. It still made a testable claim -- a particle's")
    print("coupling to the Higgs must be proportional to its mass -- and that has been")
    print("confirmed at the LHC from the muon to the top. But the nine numbers themselves")
    print("remain unexplained. This is where a further layer would have to act.")


def layer_flavour() -> None:
    section("LAYER 6 (hypothesis) - masses and mixing angles as components of one matrix")
    pred = math.sqrt(M_D / M_S)
    print("The quark masses and the angles by which quarks mix are, in the theory, all read")
    print("off the same pair of 3x3 matrices. If those matrices have structure, angles and")
    print("masses are related. The oldest such relation (1968):")
    print(f"    Cabibbo angle  |V_us| = {V_US:.4f} +- {V_US_UNC:.4f}")
    print(f"    sqrt(m_d/m_s)         = {pred:.4f}   (quark mass ratio known to ~10%: +-{0.05 * pred:.3f})")
    print(f"    difference            = {100 * (pred / V_US - 1):+.1f}%")
    print("\nIt holds within the uncertainty, and the uncertainty is the problem: the mass")
    print("ratio carries about 4 bits, so this can never be more than suggestive until the")
    print("light quark masses are known far better.")


def summary() -> None:
    section("THE COUNT - a composition is worth (numbers explained) minus (inputs needed)")
    rows = [
        ("atomic constants and spectra", "thousands", "alpha, m_e, nuclei", "thousands", "verified to 12 digits"),
        ("hadron masses", "hundreds", "QCD scale, 3-5 quark masses", "hundreds", "verified to ~1% (lattice)"),
        ("electroweak (W, Z, photon)", "dozens", "g, g', v (+ top, Higgs)", "dozens", "verified to 0.03%"),
        ("fermion masses via the Higgs", "9", "9 numbers and v", "0", "relabelling; side-claim verified"),
        ("unified coupling", "3", "2", "1", "fails 10% (SM), ~1% (SUSY)"),
        ("Koide", "3", "2", "1", "holds to 1e-5, no theory"),
        ("Cabibbo angle from masses", "2", "1", "1", "holds within ~5%, 4-bit budget"),
    ]
    print(f"{'layer':<32}{'explains':>10}  {'from':<28}{'relations':>10}  status")
    for row in rows:
        print(f"{row[0]:<32}{row[1]:>10}  {row[2]:<28}{row[3]:>10}  {row[4]}")
    print("\nThe idea is not a new direction: it is how every past reduction worked. What it")
    print("gives the project is a test that needs no judgement: count inputs and outputs.")
    print("If the difference is zero the proposal is a relabelling. If it is positive, each")
    print("unit of difference is a relation, and each relation has an evidence budget.")


def main(path: str) -> None:
    c = parse_codata(path)
    layer_atomic(c)
    layer_projection()
    layer_electroweak(c)
    layer_unification()
    layer_masses(c)
    layer_flavour()
    summary()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
