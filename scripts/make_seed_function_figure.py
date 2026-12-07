"""Draw docs/figures/seed-function.svg, the figure at the top of README.md.

It sets out the SEED programme as an inverse problem: the measured constants are outputs,
and the question is whether a short decoder F and one initialising parameter (the seed,
written lambda) produce them. Every curve is computed here: the mass-scale hyperbola from
CODATA/PDG masses written below, and the running couplings, the Higgs quartic and the
one-loop criticality relation from the iteration-134 profile
(experiments/2026-12-07-iter134/figdata134.json, columns log10 mu/GeV, lambda_H, beta,
y_t, g1 in GUT normalisation, g2, g3). Repository numbers quoted in the figure are those of
README.md and docs/report.md.

    python scripts/make_seed_function_figure.py      # needs matplotlib (not in .venv)
"""
import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "figures" / "seed-function.svg"
PROFILE = ROOT / "experiments" / "2026-12-07-iter134" / "figdata134.json"

INK, MUTED, RULE, CARD = "#1f2328", "#57606a", "#d0d7de", "#f6f8fa"
BLUE, ORANGE, GREY, PURPLE = "#2a6fdb", "#d4720b", "#6e7781", "#8250df"

# Masses in GeV: CODATA 2022 (e, mu, p), PDG (tau 2022 value as in src/seed/ledger.py; W, Z, H, t).
MASSES = [("e", 0.51099895e-3), ("μ", 0.1056583755), ("p", 0.93827208816), ("τ", 1.77686),
          ("W", 80.3692), ("H", 125.20), ("t", 172.57)]
M_PL = 1.220890e19          # GeV, (hbar c / G)^(1/2), CODATA 2022
V_EW = 246.21965            # GeV, (sqrt(2) G_F)^(-1/2)
L_PL2 = 2.612e-70           # m^2, hbar G / c^3
H0 = 67.4e3 / 3.0857e22     # 1/s, Planck 2018 VI
OMEGA_L = 1 - 0.315
LAMBDA_CC = 3 * OMEGA_L * H0 ** 2 / 2.99792458e8 ** 2   # 1/m^2

plt.rcParams.update({"mathtext.fontset": "cm", "font.family": "DejaVu Sans", "svg.fonttype": "path",
                     "svg.hashsalt": "seed-function", "axes.linewidth": 0.8, "axes.edgecolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": 8, "ytick.labelsize": 8})

W, H = 14.0, 18.6
fig = plt.figure(figsize=(W, H))
bg = fig.add_axes([0, 0, 1, 1])
bg.set_xlim(0, W)
bg.set_ylim(0, H)
bg.axis("off")


def card(x, y, w, h, title, tag=""):
    bg.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.1", fc=CARD, ec=RULE, lw=1))
    bg.text(x + 0.18, y + h - 0.28, title, fontsize=12.5, weight="bold", color=INK, va="center")
    if tag:
        bg.text(x + w - 0.18, y + h - 0.28, tag, fontsize=8.5, color=MUTED, va="center", ha="right")


def text(x, y, s, size=9.5, color=MUTED, **kw):
    kw.setdefault("va", "center")
    bg.text(x, y, s, fontsize=size, color=color, linespacing=1.45, **kw)


def math_(x, y, s, size=14, color=INK, **kw):
    kw.setdefault("va", "center")
    bg.text(x, y, s, fontsize=size, color=color, **kw)


def axes(x, y, w, h):
    ax = fig.add_axes([x / W, y / H, w / W, h / H])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.patch.set_alpha(0)
    ax.grid(True, color=RULE, lw=0.5)
    return ax


profile = json.loads(PROFILE.read_text(encoding="utf-8"))
obs, crit = profile["obs"], profile["crit_mt"]
lg = [r[0] for r in obs]

# ---------------------------------------------------------------- title
text(0.3, H - 0.42, "SEED: is there one initialising parameter λ behind the constants of physics?", 20, INK,
     weight="bold")
text(0.3, H - 0.86, "Physics as an inverse problem. The measured constants are the outputs; SEED asks for the "
     "smallest input λ and the shortest decoder F that reproduce them,", 11)
text(0.3, H - 1.14, "and tests every candidate against random controls fixed in advance. A research programme with "
     "registered tests, not a theory.", 11)

# ---------------------------------------------------------------- row A
yA, hA = 13.55, 3.55
card(0.3, yA, 4.6, hA, "The question, as equations")
math_(0.5, yA + 2.75, r"$O_k = F_k(\lambda;\,K),\quad k = 1,\dots,N$", 15)
math_(0.5, yA + 2.15, r"$\mathrm{Universe} = \mathrm{Execute}(K,\,\lambda)$", 15)
math_(0.5, yA + 1.5, r"$(\lambda^{*},F^{*}) = \arg\min_{\lambda,F}\,[\,\chi^{2} + a\,C(F) + b\,R(F)\,]$", 14)
text(0.5, yA + 0.72, "O_k  measured dimensionless constants     K  the fixed laws\n"
     "χ²  misfit to measurement     C(F)  length of the decoder\n"
     "R(F)  conflict with known physics     λ  the seed", 8.6)
text(0.5, yA + 0.22, "Pass test: hide some O_k, fit the rest, and predict\nthe hidden ones without refitting.", 8.6, INK)

card(5.1, yA, 4.4, hA, "The outputs: inputs made dimensionless")
rows = [("α", "1/137.035999", "electromagnetism"),
        ("α_s(M_Z)", "0.1180", "strong"),
        ("sin²θ_W(M_Z)", "0.23129", "electroweak, MS-bar"),
        ("m_e/m_p", "%.4e" % (0.51099895 / 938.27208816), "matter"),
        ("m_μ/m_e", "%.3f" % (105.6583755 / 0.51099895), "lepton masses"),
        ("m_τ/m_e", "%.1f" % (1776.86 / 0.51099895), "lepton masses"),
        ("y_t(M_t)", "%.3f" % obs[0][3], "top Yukawa"),
        ("λ_H(M_t)", "%.4f" % obs[0][1], "Higgs quartic"),
        ("v/M_Pl", "%.3e" % (V_EW / M_PL), "hierarchy"),
        ("Λ l_Pl²", "%.2e" % (LAMBDA_CC * L_PL2), "cosmology"),
        ("N_f", "3", "families"),
        ("λ", "?", "the seed")]
for i, (a, b, c) in enumerate(rows):
    yy = yA + hA - 0.72 - i * 0.235
    col = ORANGE if a == "λ" else INK
    text(5.3, yy, a, 9, col)
    text(6.75, yy, b, 9, col)
    text(8.05, yy, c, 8.5, MUTED if a != "λ" else ORANGE)

card(9.7, yA, 4.0, hA, "What the repository has measured")
facts = [("28 inputs", "26 of the Standard Model with Dirac ν, plus G and Λ;\n27 of them pure numbers"),
         ("rank 14", "22 observables, atom to star, in 32 pure numbers:\n18 directions felt by none (iteration 123)"),
         ("0 matches", "within 3σ for short formulas for mass ratios\n(F003; planted recall 95%)"),
         ("λ_H(M_Pl) = −0.0106", "criticality λ_H = β = 0 needs M_t = 170.8 GeV;\nmeasured 172.57 ± 0.29 GeV"),
         ("no generator", "every shared structure found so far is\nknown physics (F005 to F008)")]
for i, (a, b) in enumerate(facts):
    yy = yA + hA - 0.7 - i * 0.57
    text(9.9, yy, a, 10, INK, weight="bold")
    text(9.9, yy - 0.27, b, 8.2)

# ---------------------------------------------------------------- row B: dependency graph
yB, hB = 9.35, 4.0
card(0.3, yB, 13.4, hB, "Step 1, refactor: what already follows from what (tree level)",
     "blue: inputs measured today   grey: derived   orange, dashed: the open question")
NW, NH = 1.55, 0.27


def node(x, y, s, kind, w=NW):
    ec = {"in": BLUE, "out": GREY, "seed": ORANGE}[kind]
    bg.add_patch(FancyBboxPatch((x - w / 2, y - NH / 2), w, NH, boxstyle="round,pad=0,rounding_size=0.06",
                                fc="white", ec=ec, lw=1.4, ls="--" if kind == "seed" else "-"))
    bg.text(x, y, s, fontsize=10.5, color=INK, ha="center", va="center")
    return (x - w / 2, x + w / 2, y)


def edge(a, b, color=GREY, dashed=False):
    bg.add_patch(FancyArrowPatch((a[1], a[2]), (b[0], b[2]), arrowstyle="-|>", mutation_scale=8, color=color,
                                 lw=0.9, ls=(0, (3, 2)) if dashed else "-", shrinkA=1, shrinkB=1))


seed = node(1.25, yB + 1.85, r"$\lambda$ = ?", "seed", 1.1)
inp_names = [r"$g_2$", r"$g_Y$", r"$g_3$ ($\alpha_s$)", r"$v$", r"$y_f$", r"$\lambda_H$", r"$T_3,\ Y$",
             r"$M_{Pl}=\sqrt{\hbar c/G}$"]
inputs = {}
for i, s in enumerate(inp_names):
    inputs[i] = node(3.6, yB + hB - 0.75 - i * 0.4, s, "in", 1.9)
    edge(seed, inputs[i], ORANGE, dashed=True)
text(1.25, yB + 1.35, "g_i = f_i(λ) ?", 9, ORANGE, ha="center")
text(1.25, yB + 0.95, "step 2: are the\ninputs themselves\noutputs of one λ?", 8.2, ORANGE, ha="center")

der = [(r"$m_W = g_2 v/2$", [0, 3]),
       (r"$m_Z = v\sqrt{g_2^2+g_Y^2}/2$", [0, 1, 3]),
       (r"$e = g_2 g_Y/\sqrt{g_2^2+g_Y^2},\ \alpha = e^2/4\pi$", [0, 1]),
       (r"$m_f = y_f\, v/\sqrt{2}$", [4, 3]),
       (r"$m_H = \sqrt{2\lambda_H}\; v$", [5, 3]),
       (r"$Q = T_3 + Y/2$", [6]),
       (r"$\Lambda_{QCD} = \mu\, e^{-2\pi/(\beta_0\alpha_s(\mu))}$", [2]),
       (r"$v/M_{Pl} = 2.02\times10^{-17}$", [3, 7])]
outs = {}
for i, (s, src) in enumerate(der):
    outs[i] = node(7.45, yB + hB - 0.75 - i * 0.4, s, "out", 3.6)
    for j in src:
        edge(inputs[j], outs[i])
grav = [r"$x = m/M_{Pl}$", r"$\alpha_G = G m^2/\hbar c = x^2$", r"$r_s/l_{Pl} = 2x$",
        r"$\bar\lambda_C/l_{Pl} = 1/x$", r"$m_p \approx c\,\Lambda_{QCD}$ (mostly)"]
gnodes = {}
for i, s in enumerate(grav):
    gnodes[i] = node(11.75, yB + hB - 0.75 - i * 0.45, s, "out", 2.95)
edge(outs[3], gnodes[0])
edge(inputs[7], gnodes[0])
for i in (1, 2, 3):
    bg.add_patch(FancyArrowPatch((11.75, yB + hB - 0.75 - (i - 1) * 0.45 - NH / 2),
                                 (11.75, yB + hB - 0.75 - i * 0.45 + NH / 2), arrowstyle="-|>",
                                 mutation_scale=7, color=GREY, lw=0.9))
edge(outs[6], gnodes[4])
text(10.3, yB + 0.4, "Most of the proton's mass is strong-interaction\nenergy, not Higgs coupling.", 8.2)

# ---------------------------------------------------------------- row C: computed curves
yC, hC = 5.0, 4.15
card(0.3, yC, 4.55, hC, "One mass variable: a hyperbola", "computed")
ax = axes(0.95, yC + 0.95, 3.7, 2.45)
xs = [10 ** (k / 20) for k in range(-25 * 20, 2 * 20 + 1)]
ax.loglog(xs, [2 * x for x in xs], color=BLUE, lw=2)
ax.loglog(xs, [1 / x for x in xs], color=ORANGE, lw=2)
ax.loglog(xs, [x * x for x in xs], color=GREY, lw=1.6, ls=(0, (4, 2)))
for name, m in MASSES:
    ax.plot([m / M_PL], [M_PL / m], "o", ms=3.5, color=ORANGE)
for lab, m, dy in (("e", 0.51099895e-3, 8), ("μ, p, τ", 0.94, 8), ("W, H, t", 120.0, 8)):
    ax.annotate(lab, (m / M_PL, M_PL / m), xytext=(0, dy), textcoords="offset points", fontsize=7.5, color=INK,
                ha="center")
ax.plot([1 / math.sqrt(2)], [math.sqrt(2)], "s", ms=4, color=INK)
ax.set_xlim(1e-24, 1e2)
ax.set_ylim(1e-50, 1e30)
ax.set_xlabel("x = m / M_Pl", fontsize=8.5, color=MUTED)
ax.text(1e-14, 1e2, "ƛ_C / l_Pl = 1/x", color=ORANGE, fontsize=8.5)
ax.text(1e-14, 1e-23, "r_s / l_Pl = 2x", color=BLUE, fontsize=8.5)
ax.text(1e-19, 1e-46, "α_G = x²", color=GREY, fontsize=8.5)
text(0.5, yC + 0.25, "r_s · ƛ_C = 2 l_Pl² for every mass; the lines cross at x = 1/√2.", 8.4, INK)

card(4.95, yC, 4.35, hC, "Couplings run with energy", "iteration-134 profile")
ax = axes(5.55, yC + 0.95, 3.55, 2.45)
for col, idx, lab in ((BLUE, 4, "α₁⁻¹ (GUT norm.)"), (ORANGE, 5, "α₂⁻¹"), (PURPLE, 6, "α₃⁻¹")):
    ys = [4 * math.pi / r[idx] ** 2 for r in obs]
    ax.plot(lg, ys, color=col, lw=2)
    ax.text(lg[0] + 0.2, ys[0] + 2.5, lab, color=col, fontsize=8.5)
ax.set_xlim(2, 19.3)
ax.set_ylim(0, 65)
ax.set_xlabel("log₁₀ (μ / GeV)", fontsize=8.5, color=MUTED)
text(5.15, yC + 0.25, "They approach but do not meet at one point in the SM:\nno single coupling at a "
     "single scale.", 8.4, INK)

card(9.4, yC, 4.3, hC, "The Higgs quartic, critical?", "iteration-134 profile")
ax = axes(10.05, yC + 0.95, 3.45, 2.45)
ax.plot(lg, [r[1] for r in obs], color=BLUE, lw=2, label="measured, M_t = 172.57 GeV")
ax.plot([r[0] for r in crit], [r[1] for r in crit], color=ORANGE, lw=2, ls=(0, (4, 2)),
        label="critical, M_t = 170.8 GeV")
ax.axhline(0, color=GREY, lw=0.8)
ax.plot([obs[-1][0]], [obs[-1][1]], "o", color=BLUE, ms=4)
ax.annotate("−0.0106 at M_Pl", (obs[-1][0], obs[-1][1]), xytext=(-75, -13), textcoords="offset points",
            fontsize=8, color=BLUE)
ax.set_xlim(2, 19.6)
ax.set_ylim(-0.03, 0.135)
ax.set_xlabel("log₁₀ (μ / GeV)", fontsize=8.5, color=MUTED)
ax.set_ylabel("λ_H(μ)", fontsize=8.5, color=MUTED)
ax.legend(fontsize=7.5, frameon=False, loc="upper right")
text(9.6, yC + 0.25, "Criticality λ_H = β_λ = 0 at M_Pl would turn one input into an\noutput; the measured top "
     "mass misses it by about 6σ (p = 0.0012).", 8.4, INK)

# ---------------------------------------------------------------- row D
yD, hD = 1.55, 3.3
card(0.3, yD, 4.55, hD, "One condition ties several couplings", "one loop")
math_(0.5, yD + 2.55, r"$16\pi^2\beta_{\lambda}\,|_{\lambda_H=0} = -6y_t^4 + \frac{3}{8}[2g_2^4+(g_2^2+g_Y^2)^2]$", 11.5)
math_(0.5, yD + 1.95, r"$\Rightarrow\; y_t^{\rm crit} = [\,(2g_2^4+(g_2^2+g_Y^2)^2)/16\,]^{1/4}$", 12.5)
ax = axes(0.95, yD + 0.45, 2.25, 1.15)
gy = [math.sqrt(3 / 5) * r[4] for r in obs]
ycrit = [((2 * r[5] ** 4 + (r[5] ** 2 + g ** 2) ** 2) / 16) ** 0.25 for r, g in zip(obs, gy)]
ax.plot(lg, [r[3] for r in obs], color=BLUE, lw=1.8)
ax.plot(lg, ycrit, color=ORANGE, lw=1.8, ls=(0, (4, 2)))
ax.set_xlim(2, 19.3)
ax.set_ylim(0.3, 1.0)
ax.tick_params(labelsize=7)
text(3.3, yD + 1.3, "y_t(μ), running", 8.2, BLUE)
text(3.3, yD + 1.05, "y_t,crit from g₂, g_Y", 8.2, ORANGE)
text(3.3, yD + 0.75, "at M_Pl: %.3f\nagainst %.3f" % (obs[-1][3], ycrit[-1]), 8.2, INK)
text(0.5, yD + 0.2, "Known since Froggatt and Nielsen (1995); not a discovery, a template.", 8.2)

card(4.95, yD, 4.35, hD, "Seed functions: the families to test")
math_(5.15, yD + 2.6, r"$g_i = f_i(\lambda)\;\Rightarrow\;\beta_i(g) = \beta_\lambda\,\frac{df_i}{d\lambda}$", 13)
text(5.15, yD + 2.12, "Reduction of couplings (Zimmermann 1985): the exact RG test", 8.2, INK)
fam = ["01 powers of λ", "02 e^(−B/λ), hierarchies", "03 one energy scale", "04 RG invariants",
       "05 a common critical point", "06 eigenvalues of an operator", "07 geometry, topology",
       "08 a discrete generating rule", "09 one scalar field", "10 combinations"]
for i, f in enumerate(fam):
    col, row = divmod(i, 5)
    text(5.15 + col * 2.1, yD + 1.72 - row * 0.3, "SEED-" + f, 8.0, INK)
text(5.15, yD + 0.12, "", 8)

card(9.4, yD, 4.3, hD, "Interactions as one kernel")
math_(9.6, yD + 2.6, r"$V(r) = s\,g\,Q_A Q_B\,\frac{e^{-\kappa r}}{r}$", 14)
krows = [("gravity", "mass", "s = −1, κ = 0"), ("electromagnetism", "charge", "s = ±1, κ = 0"),
         ("weak (Yukawa)", "weak charge", "κ = m_W c/ħ"), ("strong (Cornell)", "colour", "−a/r + b·r")]
for i, (a, b, c) in enumerate(krows):
    yy = yD + 2.05 - i * 0.27
    text(9.6, yy, a, 8.4, INK)
    text(11.15, yy, b, 8.4)
    text(12.25, yy, c, 8.4)
text(9.6, yD + 0.75, "The sign is not a glitch: exchange of an even-spin field\nattracts like sources "
     "(gravity, spin 2), odd spin repels (EM,\nspin 1). Double copy: gauge ⊗ gauge → gravity (BCJ 2010).", 8.0)

# ---------------------------------------------------------------- footer
bg.add_patch(FancyBboxPatch((0.3, 0.2), 13.4, 1.15, boxstyle="round,pad=0,rounding_size=0.1", fc="#fff8f0",
                            ec=ORANGE, lw=1))
text(0.5, 1.05, "Why F must be short and fixed first", 11, INK, weight="bold")
text(0.5, 0.58, "Without limits on F any number can be a seed: the digits of all constants can be interleaved into "
     "one real number. That stores the data and explains nothing.\nA candidate counts only if F is short, written "
     "before the comparison, beats random controls, and predicts constants it was not fitted to.", 9, INK)

fig.savefig(OUT, format="svg", metadata={"Date": None, "Creator": None})
print("wrote", OUT, "v/M_Pl = %.4e, Lambda l_Pl^2 = %.3e, y_t crit at M_Pl %.4f vs %.4f"
      % (V_EW / M_PL, LAMBDA_CC * L_PL2, ycrit[-1], obs[-1][3]))
