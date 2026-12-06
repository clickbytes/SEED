from __future__ import annotations
import json, re, glob, sys, warnings
from collections import Counter
import numpy as np
warnings.filterwarnings("ignore")
sys.path.insert(0, r"C:/Users/ppotepa/AppData/Local/Temp/claude/s/174416614206/scratchpad/pk")
import sympy as sp
from sympy.parsing.latex import parse_latex
B = chr(92)
BAD = ["sum", "int", "partial", "nabla", "mathbf", "boldsymbol", "vec", "cdot", "times", "hat", "text", "underbrace", "implies", "mu", "nu", "bm", "mathrm", "ldots", "dots", "begin", "|", "delta", "Delta"]
stats = Counter()
cands = []
for f in sorted(glob.glob("../../data/wikipedia-lagrangian/*.json")):
    try:
        w = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]
    except Exception:
        continue
    for m in re.finditer(r"<math[^>]*>(.*?)</math>", w, re.S):
        t = m.group(1).strip().rstrip(",.;").strip()
        stats["math"] += 1
        if not re.match(r"^(" + re.escape(B) + r"mathcal\{L\}|L)\s*=", t):
            continue
        stats["L = ..."] += 1
        if t.count("=") != 1:
            stats["not single ="] += 1; continue
        if any((B + b) in t or b == "|" and b in t for b in BAD):
            stats["skip words"] += 1; continue
        dots = re.findall(re.escape(B) + r"dot\s*(?:\{([^{}]+)\}|(" + re.escape(B) + r"?[A-Za-z]+(?:_\{?[A-Za-z0-9]+\}?)?))", t)
        toks = [a or b for a, b in dots]
        if not toks:
            stats["no dotted token"] += 1; continue
        cands.append((f.split("L_")[-1][:22], t, toks))
print("candidates:", dict(stats), "-> with dotted tokens and no skip words:", len(cands))

valid = []
pool = list("ABCDFGHJKNPQRSTUVWXYZ")
for page, t, toks in cands:
    uniq = []
    for x in toks:
        if x not in uniq:
            uniq.append(x)
    used = set(re.findall(r"[A-Z]", re.sub(re.escape(B) + r"[A-Za-z]+", "", t)))
    free = [c for c in pool if c not in used]
    if len(free) < len(uniq):
        stats["too many tokens"] += 1; continue
    s = t
    mapping = {}
    for k, x in enumerate(uniq):
        ph = free[k]; mapping[ph] = x
        s = re.sub(re.escape(B) + r"dot\s*\{" + re.escape(x) + r"\}|" + re.escape(B) + r"dot\s*" + re.escape(x) + r"(?![A-Za-z0-9_])", ph, s)
    s = s.replace(B + "left", "").replace(B + "right", "").replace(B + "tfrac", B + "frac").replace(B + "dfrac", B + "frac").replace(B + "varphi", B + "phi").replace(B + "mathcal{L}", "L").replace(B + ",", " ").replace(B + " ", " ")
    try:
        e = parse_latex(s)
    except Exception:
        stats["parse failed"] += 1; continue
    if not isinstance(e, sp.Equality):
        stats["not equality"] += 1; continue
    rhs = e.rhs
    coords = {}
    for ph, x in mapping.items():
        try:
            cs = parse_latex(x)
        except Exception:
            cs = sp.Symbol(re.sub(r"[^A-Za-z0-9_]", "", x) or "x")
        coords[sp.Symbol(ph)] = cs
    rep = {}
    for ph, cs in coords.items():
        rep[ph] = sp.Symbol("v_" + re.sub(r"[^A-Za-z0-9_]", "", str(cs)), positive=True)
    rhs = rhs.xreplace(rep)
    csyms = {}
    for cs in coords.values():
        csyms[cs] = sp.Symbol(re.sub(r"[^A-Za-z0-9_]", "", str(cs)), positive=True)
    rhs = rhs.xreplace({c: csyms[c] for c in csyms})
    qs = list(csyms.values()); vs = [sp.Symbol("v_" + str(q), positive=True) for q in qs]
    rhs = rhs.xreplace({sp.Symbol(str(q)): q for q in qs})
    if rhs.has(sp.Function) and rhs.atoms(sp.Function) - {sp.sin, sp.cos}:
        pass
    valid.append((page, t, rhs, qs, vs))
print("parsed valid Lagrangians:", len(valid), dict(stats))
tot_c = 0; found = []
for page, t, rhs, qs, vs in valid:
    cyc = [q for q, v in zip(qs, vs) if sp.simplify(sp.diff(rhs, q)) == 0 and rhs.has(v)]
    found.append(len(cyc))
    print(f"  {page:22s} | L = {str(rhs)[:70]:70s} | coordinates {[str(q) for q in qs]} | cyclic {[str(q) for q in cyc]}")
multi = [(p, t, r, qs, vs) for p, t, r, qs, vs in valid if len(qs) >= 2]
real = sum(len([q for q, v in zip(qs, vs) if sp.simplify(sp.diff(r, q)) == 0 and r.has(v)]) for _, _, r, qs, vs in multi)
ncoord = sum(len(m[3]) for m in multi)
print(f"multi-coordinate valid Lagrangians: {len(multi)}; coordinates {ncoord}; cyclic with non-zero momentum {real}")
rng = np.random.default_rng(20261295)
def redraw(r, qs, vs):
    def rec(e):
        if e in qs or e in vs:
            j = int(rng.integers(len(qs)))
            return (qs if e in qs else vs)[j]
        return e.func(*[rec(a) for a in e.args]) if e.args else e
    return rec(r)
if ncoord >= 8:
    nul = []
    for _ in range(200):
        c = 0
        for _, _, r, qs, vs in multi:
            r2 = redraw(r, qs, vs)
            c += sum(1 for q, v in zip(qs, vs) if sp.simplify(sp.diff(r2, q)) == 0 and r2.has(v))
        nul.append(c)
    nul = np.array(nul)
    print(f"null mean {nul.mean():.1f}, 95% [{np.percentile(nul,2.5):.0f}, {np.percentile(nul,97.5):.0f}]; real {real}; above: {real > np.percentile(nul,97.5)}")
else:
    print(f"fewer than 8 coordinates: gate 2 untestable")
