"""The whole plan of SEED as one tree: one source of data, two outputs.

Writes docs/plan-tree-full.md (a mermaid tree for GitHub) and, if a path is given, the whiteboard operations
(JSON) used for the board view. Statuses: done, closed (label starts with a cross), live, next (the session
can run it), owner (the owner's decision). Update the data here and rerun; never edit the outputs by hand.
Usage: python scripts/make_plan_tree.py [whiteboard-ops.json]"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = "Is there a short rule behind the free numbers of physics?\nNo candidate passes through iteration 203"
TITLE = "SEED: the whole plan (after iteration 203)"
SUMMARY = ("One question, nine branches. Most branches are answered: formulas share only known physics, "
           "numerology is closed, and symmetry fixes the structure, not the values. What lives: λ = 0 at the "
           "Planck scale (top mass 170.97 ± 0.48 GeV), inflation, and the modulus τ for the neutrinos. Each now "
           "waits for a measurement; no joint rule exists in print (it. 156, 158). Next for the session: project DESERT, P2. Yours: S4, S5, S6, the name and visibility.")

BRANCHES = [
    ("Formulas", "one generator?", [
        ("F005 shared pieces: 9.3% of 100 formulas", "done"),
        ("F006 exact limits: not replicated", "done"),
        ("F007 symmetry and scaling: weak", "done"),
        ("F008 π as sphere, cycle, Gaussian", "done"),
        ("✗ F001 units fix laws: withdrawn", "closed"),
        ("✗ F003 numerology on constants", "closed"),
        ("✗ F004 cross-domain forms", "closed"),
        ("S6 rerun F005 nulls, 5,000 draws", "owner")]),
    ("Numbers", "how many are free?", [
        ("32 free inputs counted (it. 106, 116)", "done"),
        ("couplings do not meet: 77σ (it. 104)", "done"),
        ("core five felt everywhere (it. 148)", "done"),
        ("three shapes of dependence (it. 152)", "done"),
        ("✗ numerology: stopping rule", "closed"),
        ("Koide m_τ, lead 31 (E3)", "live"),
        ("antimatter numbers, lead 46 (it. 153)", "live"),
        ("✗ S7 relaxation: v is an input (it. 162)", "closed")]),
    ("Structure", "what fixes it?", [
        ("charges from anomalies (it. 114, 115)", "done"),
        ("smallest generation with masses (it. 124)", "done"),
        ("hydrogen, deuterium windows (it. 125)", "done"),
        ("13 operators, no θ term (it. 132)", "done"),
        ("✗ Z6 quotient: narrowed (it. 136)", "closed"),
        ("✗ fractal law of EM (H3): excluded (it. 157)", "closed")]),
    ("Branch Λ", "λ as the seed", [
        ("✗ λ drives the others? no (it. 140)", "closed"),
        ("near-criticality: 1 in 1,000 (it. 134)", "done"),
        ("✗ λ = β = 0 at M_Pl: 4.4σ (it. 140)", "closed"),
        ("✗ several Planck conditions (it. 141)", "closed"),
        ("✗ bare Higgs mass zero: T 4.45 (it. 144)", "closed"),
        ("λ = 0 at M_Pl: top 170.97 ± 0.48 (it. 146)", "live"),
        ("same for m_t(m_t): 161.44 ± 0.29 (E14, it. 164)", "live"),
        ("2009 Higgs mass came true (it. 150)", "done"),
        ("✗ S1 joint top mass and r: none (it. 156)", "closed")]),
    ("Desert", "is the gap empty?", [
        ("charter: budget 0.0019 in λ (it. 165)", "done"),
        ("meter today: +0.009 ± 0.005, bosons", "live"),
        ("P1 ledger of residents", "next"),
        ("P2 engine: scalar, neutrinos, jump", "next"),
        ("P3 the map of the desert", "next"),
        ("P4 dark matter against the budget", "next"),
        ("P5 neutrinos; candidate E15 (νMSM)", "next"),
        ("P6 inflation jumps, the Planck end", "next"),
        ("P7 the meter, registered before W1", "next"),
        ("P8 the two camps in bits", "next"),
        ("W6 Higgs self-coupling, HL-LHC", "live")]),
    ("Seed families", "SEED-01 to 10", [
        ("✗ 01, 02 one seed, integers: p 0.434", "closed"),
        ("✗ 03 one scale: not in the SM (1991)", "closed"),
        ("✗ 04 running invariants (Λ5)", "closed"),
        ("05 critical point: λ = 0 at M_Pl", "live"),
        ("06 spectral seed, lead 42 (S4)", "owner"),
        ("07 geometry: the modulus τ", "live"),
        ("Quark RL: 28,800 Fourier assignments fail (it. 166)", "closed"),
        ("Mass screening: 32/32 planted targets (it. 167)", "done"),
        ("Continuous p,q: up mass ratios exclude this family (it. 168)", "closed"),
        ("Permutation flavour model: external decay ratio (it. 169)", "closed"),
        ("Analytic CKM bound for the hierarchical branch (it. 170)", "closed"),
        ("Cabibbo to atmospheric mixing: E16 awaits beam data (it. 171)", "live"),
        ("CSD2 tau invariant: E17 awaits beam data (it. 186)", "live"),
        ("Quark texture: E18 awaits direct alpha data (it. 192)", "live"),
        ("Shared vectorlike catalogue: joint fits found (it. 199)", "done"),
        ("Both lepton CP halves viable at zero mismatch (it. 202, 204, 206)", "done"),
        ("Expanded catalogue adds a viable operator class (it. 209)", "done"),
        ("Both alignments reproduce one common mass, CP and atmospheric triplet (it. 219)", "done"),
        ("Reciprocal CSD2 root fails atmospheric gate (it. 203)", "closed"),
        ("✗ 08 discrete rule: not forced", "closed"),
        ("09 one field: Higgs inflation", "live"),
        ("✗ 10 combination: −8.15 bits (it. 155)", "closed"),
        ("S5 the form of SEED-10", "owner")]),
    ("Outside rules", "that predicted", [
        ("asymptotic safety: Higgs 2009 (E5)", "done"),
        ("inflation: n_s 1981 (E9, E10), 2σ", "live"),
        ("selection: Λ 1997 (E11)", "done"),
        ("modular τ for leptons (E6, E7)", "live"),
        ("leptogenesis: matter surplus (E8)", "live"),
        ("lead 48: near symmetric points", "live"),
        ("✗ S2 census: no measure, cannot decide (it. 163)", "closed"),
        ("S3 NuFIT 6.0: no row killed, E8 weaker (it. 161)", "done"),
        ("✗ top Yukawa fixed point 1981: missed", "closed"),
        ("✗ S8 asymptotic safety: one relation only (it. 158)", "closed"),
        ("SMASH: one scale 1e11 GeV, five problems (E12)", "live"),
        ("criticality from inflation: r ~ 1e-8 (E13)", "live")]),
    ("Envelope", "what decides it", [
        ("W1 top threshold scan: E1, E2, E5, E14", "live"),
        ("W2 r, LiteBIRD, CMB-S4: E9, E10, E12, E13", "live"),
        ("W3 DESI, Euclid dark energy: E6 to E8", "live"),
        ("W4 JUNO, DUNE, Hyper-K: E6 to E8", "live"),
        ("W5 axion searches 50–200 μeV: E12", "live"),
        ("+9.85 bits if top, r, δ land on centre (14 rows)", "live"),
        ("10.8 bits if α_s is also known to ± 0.0001", "live"),
        ("✗ S10 rows not one picture: E8 clashes (it. 160)", "closed")]),
    ("Process", "your decisions", [
        ("framework core, review 156, plan graph", "done"),
        ("reviews 128, 149, 154", "done"),
        ("ten kinds of uncertainty", "done"),
        ("name, visibility, QUDT report", "owner")]),
]

LEGEND = [("done, or closed (✗)", "white"), ("live: waits for a test or a measurement", "blue"),
          ("next: the session runs it", "yellow"), ("your decision", "peach")]
BOARD_COLOR = {"done": "white", "closed": "white", "live": "blue", "next": "yellow", "owner": "peach"}


def mermaid() -> str:
    out = ["flowchart LR", f'  R["{ROOT.replace(chr(10), "<br/>")}"]:::root']
    for b, (name, sub, leaves) in enumerate(BRANCHES):
        out.append(f'  R --> B{b}["{name}<br/>{sub}"]:::branch')
        for k, (label, st) in enumerate(leaves):
            out.append(f'  B{b} --> N{b}_{k}["{label}"]:::{st}')
    out += ["  classDef root fill:#1f2328,color:#ffffff,stroke:#1f2328",
            "  classDef branch fill:#ffffff,color:#1f2328,stroke:#1f2328,stroke-width:2px",
            "  classDef done fill:#ffffff,color:#1f2328,stroke:#8c959f",
            "  classDef closed fill:#ffffff,color:#57606a,stroke:#8c959f,stroke-dasharray:4 3",
            "  classDef live fill:#dbe9ff,color:#1f2328,stroke:#1f5fbf",
            "  classDef next fill:#fff3c4,color:#1f2328,stroke:#b58900",
            "  classDef owner fill:#ffe0c2,color:#1f2328,stroke:#d9480f"]
    return "\n".join(out)


def board_ops() -> list[dict]:
    W, GAP, H, PITCH, HY, LY = 176, 10, 62, 70, 130, 222
    width = len(BRANCHES) * W + (len(BRANCHES) - 1) * GAP
    els, n = [], 0

    def add(el):
        nonlocal n
        n += 1
        els.append((f"e{n}", el))
        return f"e{n}"

    add({"type": "text", "x": 0, "y": -240, "text": TITLE, "size": "title"})
    add({"type": "text", "x": 0, "y": -168, "wrap": 1080, "text": SUMMARY, "size": "body"})
    for k, (txt, col) in enumerate(LEGEND):
        add({"type": "shape", "kind": "rounded", "x": width - 300, "y": -240 + k * 42, "w": 300, "h": 34,
             "color": col, "size": "small", "text": txt, **({"stroke": "ink"} if col == "white" else {})})
    root = add({"type": "shape", "kind": "rounded", "x": (width - 420) // 2, "y": 0, "w": 420, "h": 66,
                "color": "white", "stroke": "ink", "size": "body", "text": ROOT})
    heads = []
    for b, (name, sub, leaves) in enumerate(BRANCHES):
        x = b * (W + GAP)
        heads.append(add({"type": "shape", "kind": "rect", "x": x, "y": HY, "w": W, "h": H, "color": "white",
                          "stroke": "ink", "size": "small", "text": f"**{name}**\n{sub}"}))
        for k, (label, st) in enumerate(leaves):
            el = {"type": "shape", "kind": "rounded", "x": x, "y": LY + k * PITCH, "w": W, "h": H,
                  "color": BOARD_COLOR[st], "size": "small", "text": label}
            if st in ("done", "closed"):
                el["stroke"] = "ink"
            add(el)
    for h in heads:
        add({"type": "arrow", "from": root, "to": h, "fromSide": "bottom", "toSide": "top", "head": "end"})
    order = [i for i, _ in els]
    ops = [{"op": "set", "path": "board/meta", "data": {"v": 1, "title": "SEED: the whole plan", "order": order}}]
    ops += [{"op": "set", "path": f"elements/{i}", "data": el} for i, el in els]
    return ops


def main():
    repo = Path(__file__).resolve().parents[1]
    counts = {}
    for _, _, leaves in BRANCHES:
        for _, st in leaves:
            counts[st] = counts.get(st, 0) + 1
    md = ["# The whole plan as one tree (generated)", "",
          "Generated by `scripts/make_plan_tree.py` from one list; edit the list there and rerun. The live plan with node cards and order is [`plan-graph.md`](plan-graph.md); the process is [`framework-core.md`](framework-core.md); the knowledge behind every node is [`review-156.md`](review-156.md).", "",
          "Legend: white done · white dashed closed (✗) · blue live (waits for a test or a measurement) · yellow next (the session runs it) · orange the owner's decision.", "",
          f"Nodes: {sum(counts.values())} leaves in {len(BRANCHES)} branches: " + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())) + ".", "",
          "```mermaid", mermaid(), "```", ""]
    (repo / "docs" / "plan-tree-full.md").write_text("\n".join(md), encoding="utf-8")
    print("wrote docs/plan-tree-full.md;", counts)
    if len(sys.argv) > 1:
        ops = board_ops()
        Path(sys.argv[1]).write_text(json.dumps(ops, ensure_ascii=False), encoding="utf-8")
        print(f"wrote {len(ops)} board operations to {sys.argv[1]}")


if __name__ == "__main__":
    main()
