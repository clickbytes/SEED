"""Iteration 148: candidate numbers by field and energy scale. Plan: docs/iterations/iter-148.md.
Reads the exponent matrix of iteration 123 (revision 2); no new physics is computed. Writes the figure
docs/figures/candidates-by-scale.svg (stdlib only)."""
from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
src = (ROOT / "experiments/2026-12-07-iter123/output-scale123-rev2.txt").read_text(encoding="utf-8").splitlines()

NAMES = ["alpha", "y_e", "s2w", "alpha_s", "r_mu", "r_tau", "y_u", "y_d", "y_s", "y_c", "y_b", "y_t", "CKM_s12", "CKM_s23", "CKM_s13", "CKM_delta",
         "mH_v", "theta_QCD", "m_nu", "dm21", "dm31", "PMNS_s12sq", "PMNS_s23sq", "PMNS_s13sq", "PMNS_delta", "v_MPl", "rho_L", "Omega_b", "Omega_c", "tau", "A_s", "n_s"]

# parse the exponent table
i0 = next(i for i, l in enumerate(src) if l.startswith("observable"))
cols = src[i0].split()[1:]
felt = {}
for l in src[i0 + 1:]:
    m = re.match(r"^(\d+) (.+?)\s{2,}(\S.*)$", l)
    if not m:
        break
    vals = m.group(3).split()
    assert len(vals) == len(cols), l
    felt[int(m.group(1))] = (m.group(2).strip(), {c for c, v in zip(cols, vals) if v != "." and abs(float(v)) > 0.1})
assert len(felt) == 22, len(felt)

FIELDS = [  # name, energy in eV, observables of iteration 123, inputs added by definition (plan)
    ("Planck scale", 1.22e28, [], []),
    ("electroweak and top", 1e11, [15, 16], ["y_t"]),
    ("flavour and tau", 2e9, [22], ["CKM_s12", "CKM_s23", "CKM_s13", "CKM_delta", "y_s", "y_c", "y_b", "theta_QCD"]),
    ("hadrons and muon", 3e8, [8, 9, 21], []),
    ("nuclear", 1e6, [10, 11, 12, 13], []),
    ("stars", 1e3, [14], []),
    ("atoms and chemistry", 1e1, [1, 2, 3, 5, 7, 20], []),
    ("neutrinos", 5e-2, [], ["m_nu", "dm21", "dm31", "PMNS_s12sq", "PMNS_s23sq", "PMNS_s13sq", "PMNS_delta"]),
    ("cosmology", 2.3e-3, [17, 18, 19], ["tau", "n_s"]),
    ("molecules and hyperfine", 1e-4, [4, 6], []),
]
rows = []
print("field                      energy (eV)  inputs  which")
for name, E, obs, add in FIELDS:
    s = set(add)
    for o in obs:
        s |= felt[o][1]
    rows.append((name, E, s))
    print(f"{name:26s} {E:10.1e}  {len(s):5d}   {', '.join(sorted(s, key=NAMES.index))}")

# per input: the lowest-energy field that feels it, and how many fields feel it
print("\ninput        fields  lowest-energy field that feels it")
lowest = {}
for n in NAMES:
    fs = [(E, name) for name, E, s in rows if n in s]
    lowest[n] = min(fs)[1] if fs else "none"
    print(f"{n:12s} {len(fs):5d}   {lowest[n]}")
silent = [n for n in NAMES if lowest[n] == "none"]
print(f"inputs felt by no field: {silent}")
union = set().union(*(s for _, _, s in rows))
print(f"inputs felt by at least one field: {len(union)} of {len(NAMES)}")

# below the nucleus, without the cosmological fields: what the everyday world needs
low = set()
for name, E, s in rows:
    if name in ("nuclear", "stars", "atoms and chemistry", "molecules and hyperfine"):
        low |= s
print(f"nuclear, stars, atoms, molecules together: {len(low)} inputs: {', '.join(sorted(low, key=NAMES.index))}")
atoms = next(s for name, _, s in rows if name == "atoms and chemistry")
print(f"atoms and chemistry alone: {len(atoms)}: {', '.join(sorted(atoms, key=NAMES.index))}")

# ---- figure: horizontal bars, fields ordered by energy (one series, values at bar ends, no legend)
OWN = {"cosmology": {"rho_L", "Omega_b", "Omega_c", "tau", "A_s", "n_s"}}
INK, INK2, GRID, SER, SER2, SURF, BAND = "#191919", "#666666", "#e6e6e6", "#257de0", "#a8cbf3", "#ffffff", "#f2f2f2"
W, ROWH, L, T = 1000, 38, 330, 96
nmax = 14
H = T + ROWH * (len(rows) + 1) + 70
bw = (W - L - 70) / nmax


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sup(E):
    e = math.floor(math.log10(E)); m = E / 10 ** e
    return (f"{m:.1f} x " if abs(m - 1) > 0.05 else "") + f"10^{e} eV"


o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Helvetica, Arial, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="{SURF}"/>',
     f'<text x="24" y="34" font-size="20" fill="{INK}" font-weight="600">How many of the 32 free inputs each field of physics feels</text>',
     f'<text x="24" y="58" font-size="13" fill="{INK2}">Fields from the highest energy (top) to the lowest. Counts: exponent table of iteration 123 (|exponent| &gt; 0.1) plus inputs felt by definition.</text>',
     f'<text x="24" y="76" font-size="13" fill="{INK2}">Light part of the cosmology bar: inputs that enter only because the vacuum energy is measured in proton units.</text>']
for n in range(0, nmax + 1, 2):
    x = L + n * bw
    o.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{T - 6}" y2="{T + ROWH * (len(rows) + 1)}" stroke="{GRID}" stroke-width="1"/>')
    o.append(f'<text x="{x:.1f}" y="{T + ROWH * (len(rows) + 1) + 20}" font-size="12" fill="{INK2}" text-anchor="middle">{n}</text>')
o.append(f'<text x="{L + nmax * bw / 2:.1f}" y="{H - 18}" font-size="13" fill="{INK}" text-anchor="middle">number of free inputs that matter for the field</text>')
y = T
for k, (name, E, s) in enumerate(rows):
    if k == 1:  # the desert row between the Planck scale and the top quark
        o.append(f'<rect x="16" y="{y + 4}" width="{W - 32}" height="{ROWH - 8}" fill="{BAND}"/>')
        o.append(f'<text x="24" y="{y + ROWH / 2 + 5}" font-size="13" fill="{INK2}">no measured physics from about 200 GeV up to the Planck scale (17 decades)</text>')
        y += ROWH
    cy = y + ROWH / 2
    o.append(f'<text x="24" y="{cy + 5}" font-size="14" fill="{INK}">{esc(name)}</text>')
    o.append(f'<text x="{L - 12}" y="{cy + 5}" font-size="12" fill="{INK2}" text-anchor="end">{sup(E)}</text>')
    n = len(s); own = len(OWN.get(name, s) & s)
    tip = esc(f"{name}: {n} inputs ({', '.join(sorted(s, key=NAMES.index)) or 'none'})")
    if n:
        o.append(f'<g><title>{tip}</title>')
        o.append(f'<rect x="{L}" y="{cy - 9}" width="{own * bw - 1:.1f}" height="18" rx="4" fill="{SER}"/>')
        if own < n:
            o.append(f'<rect x="{L + own * bw + 1:.1f}" y="{cy - 9}" width="{(n - own) * bw - 1:.1f}" height="18" rx="4" fill="{SER2}"/>')
        o.append('</g>')
    o.append(f'<text x="{L + n * bw + 8:.1f}" y="{cy + 5}" font-size="13" fill="{INK}">{n if n else "0 (no observable; G sets the unit)"}</text>')
    y += ROWH
o.append("</svg>")
out = ROOT / "docs/figures/candidates-by-scale.svg"
out.write_text("\n".join(o), encoding="utf-8")
print(f"\nfigure written: {out.relative_to(ROOT)}")
