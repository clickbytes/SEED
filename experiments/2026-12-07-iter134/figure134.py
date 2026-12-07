"""Infographic: the Higgs quartic lambda, its origin, the criticality condition and how far it is missed.
Run: python figure134.py figdata134.json OUT.png en|pl  (data from figdata134.py; needs matplotlib)
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

D = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
LANG = sys.argv[3] if len(sys.argv) > 3 else "pl"


def T(pl, en):
    return pl if LANG == "pl" else en


def num(x, fmt):
    s = format(x, fmt)
    return s.replace(".", ",") if LANG == "pl" else s


TXT, TXT2, GRID, SURF, PANEL = "#191919", "#666666", "#e3e3e3", "#ffffff", "#f6f7f9"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "text.color": TXT, "axes.labelcolor": TXT,
                     "xtick.color": TXT2, "ytick.color": TXT2, "axes.edgecolor": "#bbbbbb", "mathtext.fontset": "dejavusans"})
W, H = 15, 23
fig = plt.figure(figsize=(W, H), dpi=130, facecolor=SURF)

obs = np.array(D["obs"])
LOG_L0 = obs[np.argmax(obs[:, 1] < 0), 0]
LOG_B0 = obs[np.argmax(obs[:, 2] > 0), 0]


def sci(logv):
    e = int(np.floor(logv)); m = 10 ** (logv - e)
    sup = str(e).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return f"{m:.0f}·10{sup}"


def panel(x, y, w, h, title, n):
    ax = fig.add_axes([x, y, w, h]); ax.set_axis_off()
    ax.add_patch(FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0,rounding_size=0.02", transform=ax.transAxes,
                                facecolor=PANEL, edgecolor="#e1e4e8", linewidth=1))
    dx = 0.018 / w
    ax.text(dx, 1 - 0.012 / h, str(n), transform=ax.transAxes, fontsize=13, color=SURF, fontweight="bold", va="top", ha="center",
            bbox=dict(boxstyle="circle,pad=0.3", facecolor=TXT, edgecolor="none"))
    ax.text(dx + 0.022 / w, 1 - 0.012 / h, title, transform=ax.transAxes, fontsize=17, fontweight="bold", va="top")
    return ax


def style(ax):
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)


# ---------------- header
fig.text(0.04, 0.975, T("λ — samosprzężenie Higgsa", "λ — the Higgs self-coupling"), fontsize=30, fontweight="bold", va="top")
fig.text(0.04, 0.955, T("Skąd się bierze, jaki warunek mogłoby spełniać na skali Plancka i jak daleko mu do niego brakuje",
                        "Where it comes from, which condition it might satisfy at the Planck scale, and how far it is from it"),
         fontsize=15, color=TXT2, va="top")
fig.text(0.04, 0.942, T("Projekt SEED, iteracja 134 (2026-12-07). Liczby: bieg sprzężeń w 3 pętlach (funkcje β z Buttazzo i in. 2013), dane PDG.",
                        "SEED project, iteration 134 (2026-12-07). Numbers: three-loop running (beta functions of Buttazzo et al. 2013), PDG data."),
         fontsize=11, color=TXT2, va="top")

# ---------------- 1. genesis
a1 = panel(0.03, 0.765, 0.94, 0.165, T("Geneza: czym jest λ", "Origin: what λ is"), 1)
a1.text(0.03, 0.80, T("Potencjał pola Higgsa:", "Higgs potential:") + r"   $V(H) = -\mu^2\,|H|^2 + \lambda\,|H|^4$", fontsize=15, va="top", transform=a1.transAxes)
a1.text(0.03, 0.64, T(r"Minimum przy $v = 246{,}22$ GeV (z rozpadu mionu).   Masa Higgsa:   $m_H^2 = 2\lambda v^2$",
                      r"Minimum at $v = 246.22$ GeV (from muon decay).   Higgs mass:   $m_H^2 = 2\lambda v^2$"), fontsize=14, va="top", transform=a1.transAxes)
a1.text(0.03, 0.49, T(r"$\Rightarrow\ \lambda = m_H^2/(2v^2) = 125{,}20^2/(2\cdot 246{,}22^2) \approx 0{,}129$   ($\overline{\rm MS}$ przy $\mu = M_t$: 0,126)",
                      r"$\Rightarrow\ \lambda = m_H^2/(2v^2) = 125.20^2/(2\cdot 246.22^2) \approx 0.129$   ($\overline{\rm MS}$ at $\mu = M_t$: 0.126)"),
        fontsize=14, va="top", transform=a1.transAxes)
a1.text(0.03, 0.31, T("λ mówi, jaki kształt ma próżnia (jak stromo rośnie potencjał), a nie ile „waży” pusta\n"
                      "przestrzeń — to robi stała kosmologiczna Λ Einsteina. W Modelu Standardowym λ jest\n"
                      "wolnym parametrem: wartość mierzymy, nikt jej nie wyprowadza. Zmienia się z energią\n"
                      "(„biegnie”), bo pętle cząstek ją poprawiają.",
                      "λ sets the shape of the vacuum (how steeply the potential rises), not how much empty\n"
                      "space weighs: that is Einstein's cosmological constant Λ. In the Standard Model λ is a\n"
                      "free parameter: its value is measured, not derived. It changes with energy (it 'runs'),\n"
                      "because loops of particles correct it."),
        fontsize=12.5, va="top", transform=a1.transAxes, linespacing=1.45)
hist = [("1964", T("Higgs i in.: mechanizm, λ jako parametr", "Higgs et al.: the mechanism, λ a parameter")),
        ("1995", T("Froggatt–Nielsen: λ = β = 0 → m_H = 135 ± 9", "Froggatt–Nielsen: λ = β = 0 → m_H = 135 ± 9")),
        ("2009", T("Shaposhnikov–Wetterich: m_H ≈ 126 GeV", "Shaposhnikov–Wetterich: m_H ≈ 126 GeV")),
        ("2012", T("odkrycie bozonu Higgsa: ok. 125 GeV", "Higgs discovery: about 125 GeV")),
        ("2013", T("Buttazzo i in.: „prawie krytyczny”", "Buttazzo et al.: 'near-critical'")),
        ("2026", T("SEED: czy to przypadek? (test z nullą)", "SEED: is it chance? (test with a null)"))]
a1.text(0.645, 0.80, T("Historia", "History"), fontsize=13.5, fontweight="bold", va="top", transform=a1.transAxes)
for k, (yr, lab) in enumerate(hist):
    a1.text(0.645, 0.67 - k * 0.105, yr, fontsize=11.5, fontweight="bold", va="top", transform=a1.transAxes)
    a1.text(0.695, 0.67 - k * 0.105, lab, fontsize=11.5, va="top", transform=a1.transAxes)

# ---------------- 2. running
a2 = panel(0.03, 0.505, 0.94, 0.25, T("Bieg λ(μ): od skali kwarka top do skali Plancka", "Running λ(μ): from the top-quark scale to the Planck scale"), 2)
ax = fig.add_axes([0.09, 0.535, 0.56, 0.18]); style(ax)
cases = [("obs", BLUE, T("pomiar: M_t = 172,57, M_h = 125,20 GeV", "measured: M_t = 172.57, M_h = 125.20 GeV")),
         ("crit_mt", ORANGE, T("M_t = 170,81 GeV: λ(M_Pl) = 0", "M_t = 170.81 GeV: λ(M_Pl) = 0")),
         ("double", AQUA, T("M_t = 174,26, M_h = 132,0: λ = β = 0 przy M_Pl", "M_t = 174.26, M_h = 132.0: λ = β = 0 at M_Pl"))]
for key, col, lab in cases:
    a = np.array(D[key]); ax.plot(a[:, 0], a[:, 1], color=col, lw=2.2, label=lab)
ax.axhline(0, color=TXT, lw=1)
ax.axvline(np.log10(1.22e19), color=TXT2, lw=1, ls="--"); ax.text(np.log10(1.22e19) - 0.15, 0.06, "M_Pl", ha="right", color=TXT2, fontsize=11)
ax.set_xlabel(T("log₁₀(μ / GeV) — skala energii", "log₁₀(μ / GeV) — energy scale")); ax.set_ylabel("λ(μ)")
ax.set_xlim(2.2, 19.3); ax.set_ylim(-0.03, 0.135)
ax.legend(loc="upper right", frameon=False, fontsize=10.5)
ax.annotate(T(f"λ = 0 przy ~{sci(LOG_L0)} GeV", f"λ = 0 at ~{sci(LOG_L0)} GeV"), xy=(LOG_L0, 0), xytext=(LOG_L0 - 3.6, -0.022), fontsize=10.5,
            arrowprops=dict(arrowstyle="-", color=TXT2, lw=1))
ax.annotate(f"λ(M_Pl) = {num(D['planck_obs']['lam'], '.4f').replace('-', '−')}", xy=(19.08, D["planck_obs"]["lam"]), xytext=(13.3, -0.026),
            fontsize=10.5, arrowprops=dict(arrowstyle="-", color=TXT2, lw=1))
a2.text(0.69, 0.80, T("Co ciągnie λ w dół, a co w górę", "What pulls λ down and what pushes it up"), fontsize=13.5, fontweight="bold", va="top", transform=a2.transAxes)
a2.text(0.69, 0.71, T("• kwark top (sprzężenie y_t ≈ 0,94)\n   ciągnie w dół: człon −6 y_t⁴\n\n"
                      "• bozony W, Z i hiperładunek\n   pchają w górę: człon +⅜(2g⁴ + (g²+g′²)²)\n\n"
                      f"• λ przechodzi przez zero ok. {sci(LOG_L0)} GeV,\n   a jej bieg (β) zatrzymuje się\n   ok. {sci(LOG_B0)} GeV, tuż pod M_Pl\n\n"
                      "Próżnia jest metastabilna: głębsze\nminimum istnieje, ale przejście trwa\ndłużej niż wiek Wszechświata\n(Buttazzo i in.).",
                      "• the top quark (coupling y_t ≈ 0.94)\n   pulls down: the term −6 y_t⁴\n\n"
                      "• W, Z bosons and hypercharge\n   push up: the term +⅜(2g⁴ + (g²+g′²)²)\n\n"
                      f"• λ crosses zero near {sci(LOG_L0)} GeV,\n   and its running (β) stops\n   near {sci(LOG_B0)} GeV, just below M_Pl\n\n"
                      "The vacuum is metastable: a deeper\nminimum exists, but tunnelling takes\nlonger than the age of the Universe\n(Buttazzo et al.)."),
        fontsize=11.5, va="top", transform=a2.transAxes, linespacing=1.3)

# ---------------- 3. derivation
a3 = panel(0.03, 0.305, 0.94, 0.19, T("Wyprowadzenie: warunek „płaskiej próżni” na skali Plancka", "Derivation: the 'flat vacuum' condition at the Planck scale"), 3)
a3.text(0.03, 0.80, T("Bieg w 1 pętli:", "One-loop running:") + r"   $16\pi^2\,\dfrac{d\lambda}{d\ln\mu} = 24\lambda^2 - 6y_t^4 + \dfrac{3}{8}\left(2g^4 + (g^2+g'^2)^2\right) + \lambda\,(12y_t^2 - 9g^2 - 3g'^2)$",
        fontsize=14, va="top", transform=a3.transAxes)
a3.text(0.03, 0.59, T("Warunek (Froggatt–Nielsen 1995, „punkt wielokrotny”):", "Condition (Froggatt–Nielsen 1995, 'multiple point'):") +
        r"   $\lambda(M_{Pl}) = 0$   " + T("i", "and") + r"   $\beta_\lambda(M_{Pl}) = 0$", fontsize=14, va="top", transform=a3.transAxes)
a3.text(0.03, 0.44, T("Przy λ = 0 drugi warunek daje relację:", "At λ = 0 the second condition gives:") + r"   $6\,y_t^4 = \dfrac{3}{8}\left(2g^4 + (g^2+g'^2)^2\right)$",
        fontsize=14, va="top", transform=a3.transAxes)
pl = D["planck_obs"]; gp = pl["g1"] * (3 / 5) ** 0.5
rhs = 3 / 8 * (2 * pl["g2"] ** 4 + (pl["g2"] ** 2 + gp ** 2) ** 2); yneed = (rhs / 6) ** 0.25
a3.text(0.03, 0.24, T(f"Sprawdzenie przy M_Pl (sprzężenia z biegu 3-pętlowego): g = {num(pl['g2'], '.3f')}, g′ = {num(gp, '.3f')}  →  potrzebne y_t = {num(yneed, '.3f')};  faktycznie y_t(M_Pl) = {num(pl['yt'], '.3f')}",
                      f"Check at M_Pl (couplings from three-loop running): g = {pl['g2']:.3f}, g′ = {gp:.3f}  →  needed y_t = {yneed:.3f};  actual y_t(M_Pl) = {pl['yt']:.3f}"),
        fontsize=12.5, va="top", transform=a3.transAxes)
a3.text(0.03, 0.10, T("Sens: masa Higgsa przestałaby być wejściem — wynikałaby z masy top i sprzężeń cechowania (o jedno wejście mniej z 28).",
                      "Meaning: the Higgs mass would stop being an input; it would follow from the top mass and the gauge couplings (one input fewer of 28)."),
        fontsize=12.5, va="top", transform=a3.transAxes, color=TXT2)

# ---------------- 4. how far (tiles)
a4 = panel(0.03, 0.195, 0.94, 0.10, T("Jak daleko brakuje", "How far it is missed"), 4)
tiles = [("λ(M_Pl)", num(pl["lam"], ".4f").replace("-", "−"), T("cel: 0", "target: 0")),
         (T("potrzebna masa top", "top mass needed"), T("170,8 GeV", "170.8 GeV"),
          T("pomiar 172,57 ± 0,29 (6σ stat.;\nmasa z MC ≠ biegunowa o ~0,5 GeV)", "measured 172.57 ± 0.29 (6σ stat.;\nMC mass ≠ pole mass by ~0.5 GeV)")),
         (T("albo masa Higgsa", "or Higgs mass needed"), num(D["mh_needed"], ".1f") + " GeV", T("pomiar 125,20 ± 0,11 — wykluczone", "measured 125.20 ± 0.11: excluded")),
         (T("oba warunki naraz", "both conditions at once"), T("174,3 / 132,0", "174.3 / 132.0"),
          T("M_t / M_h w GeV (FN 1995:\n173 ± 5 / 135 ± 9)", "M_t / M_h in GeV (FN 1995:\n173 ± 5 / 135 ± 9)"))]
for k, (lab, val, sub) in enumerate(tiles):
    x0 = 0.03 + k * 0.243
    a4.text(x0, 0.70, lab, fontsize=11.5, color=TXT2, va="top", transform=a4.transAxes)
    a4.text(x0, 0.52, val, fontsize=21, fontweight="bold", va="top", transform=a4.transAxes)
    a4.text(x0, 0.20, sub, fontsize=9.8, color=TXT2, va="top", transform=a4.transAxes, linespacing=1.25)

# ---------------- 5. plane + 6. test
a5 = panel(0.03, 0.052, 0.55, 0.135, T("Płaszczyzna (M_t, M_h)", "The (M_t, M_h) plane"), 5)
axp = fig.add_axes([0.085, 0.074, 0.47, 0.079]); style(axp)
g = D["grid"]; Mt, Mh = np.array(g["Mt"]), np.array(g["Mh"]); L, B = np.array(g["lam"]), np.array(g["beta"])
axp.contourf(Mt, Mh, L, levels=[-1, 0], colors=["#fdebe2"])
axp.contour(Mt, Mh, L, levels=[0], colors=[ORANGE], linewidths=2.2)
axp.contour(Mt, Mh, B, levels=[0], colors=[AQUA], linewidths=2.2)
axp.add_patch(Rectangle((168, 126), 10, 18, fill=False, ls="--", ec=TXT2, lw=1.2))
axp.text(168.3, 143.2, "FN 1995", fontsize=9.5, color=TXT2, va="top")
axp.errorbar([172.57], [125.20], xerr=[0.29], yerr=[0.11], fmt="o", color=BLUE, ms=7, mec=SURF, mew=1.5, capsize=3, zorder=5)
axp.plot([174.26], [132.0], "D", color=TXT, ms=7, mec=SURF, mew=1.5, zorder=5)
axp.text(172.9, 121.5, T("pomiar", "measured"), fontsize=10)
axp.text(174.8, 130.3, "λ = β = 0", fontsize=10)
axp.text(164.3, 116.6, "λ(M_Pl) = 0", fontsize=10, color=TXT, rotation=33)
axp.text(180.2, 134.0, "β(M_Pl) = 0", fontsize=10, color=TXT)
axp.text(176.0, 112.0, T("λ(M_Pl) < 0\n(metastabilnie)", "λ(M_Pl) < 0\n(metastable)"), color=TXT2, fontsize=9)
axp.set_xlabel("M_t (GeV)"); axp.set_ylabel("M_h (GeV)"); axp.set_xlim(160, 185); axp.set_ylim(110, 150)

a6 = panel(0.60, 0.052, 0.37, 0.135, T("Czy to przypadek?", "Is it chance?"), 6)
a6.text(0.06, 0.76, T("Losowe pary (M_t, M_h), po 20 000:", "Random (M_t, M_h), 20,000 each:"), fontsize=11.5, va="top", transform=a6.transAxes)
a6.text(0.06, 0.63, T("p = 0,0012", "p = 0.0012"), fontsize=22, fontweight="bold", va="top", transform=a6.transAxes)
a6.text(0.06, 0.46, T("równomierny 50–300 GeV (23 z 20 000)", "uniform 50–300 GeV (23 of 20,000)"), fontsize=10.5, color=TXT2, va="top", transform=a6.transAxes)
a6.text(0.06, 0.37, T("p = 0,00025", "p = 0.00025"), fontsize=22, fontweight="bold", va="top", transform=a6.transAxes)
a6.text(0.06, 0.20, T("logarytmiczny 10–1000 GeV (4 z 20 000)", "log-uniform 10–1000 GeV (4 of 20,000)"), fontsize=10.5, color=TXT2, va="top", transform=a6.transAxes)
a6.text(0.06, 0.10, T("≈ 10–12 bitów z 263; trop, nie odkrycie", "≈ 10–12 bits of 263; a lead, not a finding"), fontsize=10.5, va="top", transform=a6.transAxes)

fig.text(0.04, 0.044, T("Zastrzeżenia: test nie był ślepy (bliskość krytyczności znana z literatury); rozkłady losowania to wybór; sprzężenia cechowania stałe;\n"
                        "dopasowanie przy M_t uproszczone poza punktem obserwowanym. Pozostałe 26 wejść (masy fermionów, mieszania): warunek ich nie dotyczy.",
                        "Caveats: the test was not blind (near-criticality was known from the literature); the priors are choices; gauge couplings held fixed;\n"
                        "matching at M_t simplified away from the observed point. The other 26 inputs (fermion masses, mixings) are untouched by the condition."),
         fontsize=9.8, color=TXT2, va="top", linespacing=1.35)
fig.text(0.04, 0.010, T("Źródła", "Sources") + ": Froggatt, Nielsen hep-ph/9511371; Shaposhnikov, Wetterich 0912.0208; Buttazzo et al. 1307.3536; PDG 2024; "
         + T("repo SEED", "SEED repository") + ": docs/iterations/iter-134-report.md", fontsize=9, color=TXT2, va="bottom")
fig.savefig(OUT, dpi=130, facecolor=SURF)
print("saved", OUT)
