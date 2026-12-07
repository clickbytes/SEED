"""Draw docs/figures/lambda-verdict.svg: what the repository found about "lambda as the main parameter".

Numbers are copied from experiments/2026-12-07-iter140/output-lambda140.txt and
experiments/2026-12-07-iter141/output-conditions141.txt (iterations 140 and 141). No dependencies.

    python scripts/make_lambda_verdict_figure.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "lambda-verdict.svg"
INK, MUTED, RULE, CARD = "#1f2328", "#57606a", "#d0d7de", "#f6f8fa"
GREEN, AMBER, RED = "#1a7f37", "#9a6700", "#cf222e"

ROWS = [
    ("H-Λ0", "λ sets the other couplings", "λ(M_t)=0 moves g1, g2, g3 at M_Pl by 0.0001 %;\ny_t +1 % moves λ(M_Pl) by -100 %", "not supported", RED),
    ("H-Λ4", "all couplings are functions of λ (reduction)", "published reductions: M_H 61 to 155 GeV, primary coupling α_s,\nnone gives 125 GeV", "closed (citation)", RED),
    ("H-Λ1", "λ(M_Pl) = 0, so λ is an output", "critical top pole mass 170.81 GeV; measured is 1.9 to 2.3 σ away\n(full budget); one input of 28, 10 to 12 of 263 bits", "alive, marginal", AMBER),
    ("H-Λ2", "λ = 0 and β_λ = 0 together", "doubly critical M_h = 131.97 GeV vs 125.20 measured: 4.4 σ", "excluded", RED),
    ("H-Λ3", "several Planck-scale conditions hold at once", "of 4 conditions only λ = 0 is met; p = 0.040 / 0.033 (gate 0.01)", "not supported", RED),
]

W, H = 1200, 80 + 118 * len(ROWS) + 190
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="white"/>']


def text(x, y, s, size=18, fill=INK, weight="normal", anchor="start"):
    for i, line in enumerate(s.split("\n")):
        o.append(f'<text x="{x}" y="{y + i * (size + 5)}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{escape(line)}</text>')


text(40, 52, "λ as the main parameter: what the repository found", 32, weight="bold")
text(40, 80, "Higgs quartic λ_H, three-loop running, iterations 140 and 141 (2026-12-07). A checked list, not a derivation.", 16, MUTED)
y = 110
for hid, claim, nums, verdict, col in ROWS:
    o.append(f'<rect x="30" y="{y}" width="{W - 60}" height="104" rx="10" fill="{CARD}" stroke="{RULE}"/>')
    text(52, y + 40, hid, 24, weight="bold")
    text(140, y + 36, claim, 22, weight="bold")
    text(140, y + 68, nums, 16, MUTED)
    o.append(f'<rect x="{W - 250}" y="{y + 30}" width="200" height="40" rx="20" fill="{col}"/>')
    text(W - 150, y + 57, verdict, 18, "white", "bold", "middle")
    y += 118
text(40, y + 22, "Reading", 22, weight="bold")
text(40, y + 54, "• In the running, the other couplings set λ (top Yukawa and g3 most); λ barely sets them. As a seed that generates the rest, λ_H fails.", 17)
text(40, y + 82, "• As an output, λ_H(M_Pl) = 0 is the one version still standing; it predicts a top pole mass of 170.8 GeV and removes one input of 28.", 17)
text(40, y + 110, "• Caveats: not blind (near-criticality was known), the budget uses two choices (0.3 and 0.5 GeV), one top-mass definition keeps it below 2 σ.", 17, MUTED)
text(40, y + 138, "Sources: Buttazzo et al. 1307.3536; Steudtner 2412.09241; Holthausen, Lim, Lindner 1112.2415; Hamada, Kawai, Oda 1210.2538; Sibold et al. 1411.7155.", 14, MUTED)
o.append("</svg>")
OUT.write_text("\n".join(o), encoding="utf-8")
print("wrote", OUT)
