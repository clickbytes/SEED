"""Parse the verbatim SM RGEs of sources/sm_rge_3loop.md (Buttazzo et al. 1307.3536, App. B) into numeric functions — no hand re-typing.
Variables inside: couplings g1,g2,g3,yt,yb,ytau,lambda (even powers only in the paper's squared-coupling RGEs).
rhs(x, loops): x = (G1,G2,G3,Yt,Yb,Ytau,lam) = (g1^2,g2^2,g3^2,yt^2,yb^2,ytau^2,lambda); returns d x / d ln(mu^2)."""
import re, math
import numpy as np
import sympy as sp

G1, G2, G3, YT, YB, YTAU, LAM = sp.symbols("G1 G2 G3 Yt Yb Ytau lam", positive=True)
g1, g2, g3, yt, yb, ytau, lam = sp.symbols("g1 g2 g3 yt yb ytau lam", positive=True)
SYM = {"g1": g1, "g2": g2, "g3": g3, "yt": yt, "yb": yb, "ytau": ytau, "lam": lam}
TOK = re.compile(r"\d+\.\d+|\d+|ytau|yt|yb|lam|g[123]|\^|[()+\-/*]")


def to_sympy(s):
    s = s.replace("\u2212", "-").replace("lambda", "lam")
    toks = TOK.findall(s)
    assert "".join(toks) == re.sub(r"\s+", "", s), (s[:80], "".join(toks)[:80])
    out = []
    for i, t in enumerate(toks):
        if out and t not in ("+", "-", "*", "/", "^", ")") and out[-1] not in ("+", "-", "*", "/", "**", "("):
            out.append("*")
        out.append("**" if t == "^" else t)
    expr = "".join(out)
    return sp.sympify(expr, locals=SYM)


def squared(e):
    return e.subs({g1: sp.sqrt(G1), g2: sp.sqrt(G2), g3: sp.sqrt(G3), yt: sp.sqrt(YT), yb: sp.sqrt(YB), ytau: sp.sqrt(YTAU), lam: LAM}, simultaneous=True)


def load(path="sources/sm_rge_3loop.md"):
    txt = open(path).read()
    blocks = {}
    for eq in (96, 97, 98, 99, 101, 102, 103):
        m = re.search(rf"## Eq\. \({eq}\).*?```\n(.*?)```", txt, re.S)
        blocks[eq] = m.group(1)
    return blocks


def parse_block(block):
    """returns {loops: (prefix_expr, bracket_expr)}"""
    terms = {}
    for line in block.splitlines():
        line = line.strip().lstrip("+").strip()
        m = re.match(r"(.*?)\s*\[(.*)\]\s*$", line)
        if not m or "NOT transcribed" in line:
            continue
        pre, br = m.group(1), m.group(2)
        pre = pre.strip()
        k = re.search(r"\(4pi\)\^(\d+)", pre).group(1)
        loops = {"2": 1, "4": 2, "6": 3, "8": 4}[k]
        pref = re.sub(r"/\(4pi\)\^\d+", "", pre) or "1"
        pref = "1" if pref.strip() in ("", "1") else pref
        terms[loops] = (pref, br)
    return terms


def build():
    B = load(); X = [G1, G2, G3, YT, YB, YTAU, LAM]; exprs = {}
    rows = {96: G1, 97: G2, 98: G3, 101: YT, 102: YB, 103: YTAU, 99: LAM}
    lamb = {}
    for eq, var in rows.items():
        t = parse_block(B[eq]); tot = {}
        for loops, (pref, br) in t.items():
            p = squared(to_sympy(pref)) if pref != "1" else sp.Integer(1)
            e = p*squared(to_sympy(br))
            if loops == 4 and eq == 98:
                e = p*squared(to_sympy(br))
            tot[loops] = sp.expand(e/(16*sp.pi**2)**loops)
        exprs[eq] = tot
    f = {}
    for eq, tot in exprs.items():
        f[eq] = {L: sp.lambdify(X, e, "numpy") for L, e in tot.items()}
    return f, exprs


F, EXPRS = build()
ORDER = [96, 97, 98, 101, 102, 103, 99]


def rhs(x, loops=3):
    out = np.zeros(7)
    for i, eq in enumerate(ORDER):
        out[i] = sum(fn(*x) for L, fn in F[eq].items() if L <= loops)
    return out
