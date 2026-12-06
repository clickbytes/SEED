"""Build a symbol -> dimension map from the unit tables of the fetched Wikipedia pages."""
import json, glob, re, sys, unicodedata
from fractions import Fraction

BASES = ("M", "L", "T", "I", "Th", "N")
GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "ϵ": "epsilon", "ζ": "zeta", "η": "eta", "θ": "theta", "ϑ": "theta", "κ": "kappa", "λ": "lambda", "μ": "mu", "ν": "nu", "ξ": "xi", "π": "pi", "ρ": "rho", "σ": "sigma", "τ": "tau", "φ": "phi", "ϕ": "phi", "χ": "chi", "ψ": "psi", "ω": "omega", "Φ": "Phi", "Ω": "Omega", "Ψ": "Psi", "Σ": "Sigma", "Γ": "Gamma", "Δ": "Delta", "Θ": "Theta"}

def parse_dim(cell):
    c = cell.replace("−", "-").replace("&minus;", "-")
    if "<br" in c or "(" in c and ")" in c and "[" in c:
        return None
    c = re.sub(r"<ref.*?</ref>", "", c)
    if "dimensionless" in c.lower() or c.strip() in ("1", "{{math|1}}"):
        return tuple(Fraction(0) for _ in BASES)
    ex = [Fraction(0)] * len(BASES)
    found = False
    for m in re.finditer(r"[[]([A-ZΘ])[]](?:<sup>([^<]*)</sup>)?", c):
        sym, p = m.group(1), m.group(2)
        name = {"M": "M", "L": "L", "T": "T", "I": "I", "Θ": "Th", "N": "N"}.get(sym)
        if name is None:
            return None
        try:
            e = Fraction(p.replace("−", "-").strip()) if p else Fraction(1)
        except Exception:
            return None
        ex[BASES.index(name)] += e
        found = True
    return tuple(ex) if found else None

def symbols(cell):
    s = re.sub(r"<sub>(.*?)</sub>", lambda m: "_" + m.group(1), cell)
    s = re.sub(r"<[^>]+>", "", s).replace("''", "").replace("'''", "")
    s = re.sub(r"[[]{2}(?:[^]|]*[|])?([^]]*)[]]{2}", r"\1", s)
    out = []
    for part in re.split(r"[,;]| or ", s):
        part = part.strip()
        part = re.sub(r"\bfor\b.*", "", part).strip()
        part = "".join(GREEK.get(ch, ch) for ch in part)
        part = re.sub(r"[^A-Za-z0-9_]", "", part)
        if part and re.fullmatch(r"[A-Za-z][A-Za-z]{0,8}(_[A-Za-z0-9]{1,6})?", part):
            out.append(part)
    return out

def build(paths):
    table, conflicts = {}, set()
    for f in paths:
        w = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]
        for tab in w.split("{| class=")[1:]:
            tab = tab.split("|}")[0]
            for row in tab.split("|-")[1:]:
                lines = [l for l in row.strip().split("\n") if l.startswith(("|", "!"))]
                cells = []
                for l in lines:
                    cells.append(l[1:].strip())
                if len(cells) < 3:
                    continue
                d = parse_dim(cells[-1])
                if d is None:
                    continue
                for s in symbols(cells[1]):
                    if s in table and table[s] != d:
                        conflicts.add(s)
                    table.setdefault(s, d)
    for s in conflicts:
        table.pop(s, None)
    return table, conflicts

if __name__ == "__main__":
    paths = sorted(glob.glob("../../data/wikipedia/*.json"))
    t, c = build(paths)
    print(f"symbols with a dimension: {len(t)}; dropped as conflicting: {len(c)} {sorted(c)[:20]}")
    for k in sorted(t)[:40]:
        print(" ", k, [str(x) for x in t[k]])
