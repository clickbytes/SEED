"""QUDT quantity-kind definitions read as formulas with dimensions (iteration 122).

The QUDT vocabulary (data/qudt/, CC BY 4.0) defines 1,242 quantity kinds. Each has a dimension vector and some have a
LaTeX definition with a gloss ("where $x$ is ..."). This module turns those definitions into sympy equations and gives
each symbol the dimension of the quantity kind or physical constant its gloss names. The rules are written in
docs/iterations/iter-122.md before any statistic of the formulas is computed; this file implements them.

The turtle files are read as text and nothing in them is evaluated. LaTeX parsing needs the optional dependency
``latex`` (antlr4 4.11.1); everything before ``parse`` works without it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

import sympy as sp

BS = chr(92)                      # one backslash, built in code so that no escaping layer can change it
DATA = Path(__file__).resolve().parents[2] / "data" / "qudt"
KINDS_FILE = DATA / "VOCAB_QUDT-QUANTITY-KINDS-ALL.ttl"
CONSTANTS_FILE = DATA / "VOCAB_QUDT-CONSTANTS.ttl"

# Skipped without parsing: the word list of iteration 91 and of the feasibility count of iteration 121.
SKIP_WORDS = ("nabla", "partial", "int", "oint", "sum", "prod", "times", "hat", "vec", "dot", "ddot", "langle", "rangle",
              "operatorname", "det", "lim", "begin", "text", "Delta", "delta", "mathcal", "otimes", "bra", "ket", "mathbf",
              "underline", "overline", "bar", "prime", "mathrm{d}", "lg", "textit")
SKIP_PLAIN = ("grad", " div ", "rot ", "curl", "d}{d", "dt", "dx", "dV", "dA", "ds", "dm", "dQ", "dE", "dN", "'", "(t)", "|",
              "dB", "log_", "text", "_{ab}")
MODIFIERS = ("local", "mean", "average", "total", "instantaneous", "initial", "final", "reference", "given")
# Luminous intensity (I) and the dimensionless index (D) have no place in the project's six bases.
BASES = ("M", "L", "T", "I", "Th", "N")


@dataclass(frozen=True)
class Kind:
    id: str
    labels: tuple[str, ...]
    dv: str | None
    latex: str | None


@dataclass
class Record:
    kind: str
    tex: str = ""
    status: str = ""              # "parsed", "skip:<reason>", "fail:<reason>", "no-equation"
    lhs: str = ""
    rhs: object = None
    gloss: dict = field(default_factory=dict)
    dimensioned: bool = False
    homogeneous: bool | None = None
    table: dict = field(default_factory=dict)


# ---- reading the turtle files ------------------------------------------------------------------------------------

def _read_literal(block: str, key: str) -> str | None:
    """The string literal after ``key``: single or triple quoted, ``\\\\`` and ``\\"`` unescaped."""
    i = block.find(key + ' "')
    if i < 0:
        return None
    j = i + len(key) + 1
    triple = block.startswith('"""', j)
    j += 3 if triple else 1
    out = []
    while j < len(block):
        ch = block[j]
        if ch == BS and j + 1 < len(block):
            nxt = block[j + 1]
            out.append(nxt if nxt in ('"', BS) else ch + nxt)
            j += 2
            continue
        if triple and block.startswith('"""', j):
            break
        if not triple and ch == '"':
            break
        out.append(ch)
        j += 1
    return "".join(out)


def _labels(block: str) -> tuple[str, ...]:
    found = []
    for m in re.finditer(r'(?:rdfs:label|skos:altLabel|skos:prefLabel) "([^"]+)"(@[A-Za-z-]+)?', block):
        if m.group(2) is None or m.group(2).startswith("@en"):
            found.append(m.group(1))
    return tuple(found)


def load_kinds(path: Path = KINDS_FILE) -> dict[str, Kind]:
    text = Path(path).read_text(encoding="utf-8")
    out: dict[str, Kind] = {}
    for b in re.split(r"\n(?=quantitykind:[A-Za-z0-9_-]+\s*\n?\s+a )", text):
        m = re.match(r"quantitykind:([A-Za-z0-9_-]+)", b)
        if not m or "qudt:QuantityKind" not in b:
            continue
        dv = re.search(r"qudt:hasDimensionVector qkdv:([A-Za-z0-9-]+)", b)
        latex = _read_literal(b, "qudt:latexDefinition")
        out[m.group(1)] = Kind(m.group(1), _labels(b), dv.group(1) if dv else None, latex or None)
    return out


def load_constants(path: Path = CONSTANTS_FILE) -> dict[str, tuple[str | None, tuple[str, ...]]]:
    """Constant id to (quantity kind id, labels)."""
    text = Path(path).read_text(encoding="utf-8")
    out = {}
    for b in re.split(r"\n(?=constant:[A-Za-z0-9_-]+\s*\n\s+a qudt:PhysicalConstant)", text):
        m = re.match(r"constant:([A-Za-z0-9_-]+)", b)
        if not m:
            continue
        q = re.search(r"qudt:hasQuantityKind quantitykind:([A-Za-z0-9_-]+)", b)
        out[m.group(1)] = (q.group(1) if q else None, _labels(b))
    return out


def dv_tuple(dv: str) -> tuple[tuple[Fraction, ...] | None, str]:
    """QUDT vector name to the project's (M, L, T, I, Th, N); ``None`` when luminous intensity is used or D mixes with other bases.

    ``D1`` with every other exponent zero is a quantity of dimension one and becomes the zero vector."""
    m = re.fullmatch(r"A(-?[0-9]+(?:dot[0-9]+)?)E(-?[0-9]+(?:dot[0-9]+)?)L(-?[0-9]+(?:dot[0-9]+)?)I(-?[0-9]+(?:dot[0-9]+)?)"
                     r"M(-?[0-9]+(?:dot[0-9]+)?)H(-?[0-9]+(?:dot[0-9]+)?)T(-?[0-9]+(?:dot[0-9]+)?)D(-?[0-9]+(?:dot[0-9]+)?)", dv)
    if not m:
        return None, "unreadable"
    a, e, l, i, mass, h, t, d = (Fraction(g.replace("dot", ".")) for g in m.groups())
    if i != 0:
        return None, "luminous"
    if d != 0:
        # D1 marks a quantity of dimension one: valid only with every other exponent zero (revision 1, before the freeze)
        if all(x == 0 for x in (a, e, l, i, mass, h, t)):
            return (Fraction(0),) * 6, "ok"
        return None, "index"
    return (mass, l, t, e, h, a), "ok"


def norm_label(s: str) -> str:
    s = s.lower().replace("-", " ").replace("_", " ")
    s = re.sub(r"\s+", " ", s).strip(" .,;:")
    return re.sub(r"^(the|a|an) ", "", s)


def label_index(kinds: dict[str, Kind], constants: dict) -> dict[str, set[str]]:
    """Normalised label to the set of dimension-vector names it can denote (more than one means ambiguous)."""
    idx: dict[str, set[str]] = {}
    for k in kinds.values():
        if not k.dv:
            continue
        camel = re.sub(r"(?<!^)(?=[A-Z])", " ", k.id)
        for lab in set(k.labels) | {camel}:
            idx.setdefault(norm_label(lab), set()).add(k.dv)
    for kid, labs in constants.values():
        dv = kinds[kid].dv if kid in kinds else None
        if dv:
            for lab in labs:
                idx.setdefault(norm_label(lab), set()).add(dv)
    return idx


def phrase_variants(phrase: str) -> list[str]:
    p = norm_label(phrase)

    def mod(s):
        return re.sub(r"^(" + "|".join(MODIFIERS) + r") ", "", s)

    def cut_prep(s):
        return re.split(r" (?:in|at|for|with|per|during|when) ", s)[0]

    def cut_of(s):
        return s.split(" of ")[0]

    out, seen = [], set()
    for v in (p, mod(p), cut_prep(p), mod(cut_prep(p)), cut_of(p), mod(cut_of(p)), cut_of(cut_prep(p)), mod(cut_of(cut_prep(p)))):
        if v and v not in seen:
            seen.add(v)
            out.append(v)
    return out


def lookup(phrase: str, index: dict[str, set[str]]) -> str | None:
    """The dimension vector a gloss phrase names, or ``None`` (no match or two different vectors)."""
    for v in phrase_variants(phrase):
        hit = index.get(v)
        if hit:
            return next(iter(hit)) if len(hit) == 1 else None
    return None


# ---- the equation of a definition ----------------------------------------------------------------------------------

def first_equation(latex: str) -> str | None:
    frags = re.findall(r"\$([^$]+)\$", latex)
    cands = frags if frags else [latex]
    for f in cands:
        if f.count("=") >= 1:
            return f.strip()
    return None


def symname(tex: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", tex.replace(BS, ""))


def gloss_pairs(latex: str) -> list[tuple[str, str]]:
    pat = re.compile(r"\$([^$]{1,40})\$\s+(?:is|are|denotes|represents)\s+(?:the |an |a )?(.+?)(?=,|;|\.(?:\s|$)| and \$|$)")
    return pat.findall(latex)


def skip_reason(tex: str) -> str | None:
    if (BS + BS) in tex:
        return "line break"
    for w in SKIP_WORDS:
        if BS + w in tex:
            return "word " + w
    for w in SKIP_PLAIN:
        if w in tex:
            return "pattern " + w.strip()
    if re.search(r"_\{[A-Za-z]{2,}\}|_[A-Za-z]{2,}", tex):
        return "multi-letter subscript"
    if tex.count("=") != 1:
        return "not one equals sign"
    return None


def _balanced(s: str, i: int) -> tuple[str, int]:
    """Text inside the braces that open at ``s[i]`` and the index after the closing brace."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced braces")


def euler_to_exp(tex: str, glossed: set[str]) -> str:
    """``e^{...}`` is Euler's number unless ``e`` is glossed as a quantity (the elementary charge, for instance)."""
    if "e" in glossed:
        return tex
    out, i = [], 0
    for m in re.finditer(r"(?<![A-Za-z_" + re.escape(BS) + r"])e\^", tex):
        if m.start() < i:
            continue
        out.append(tex[i:m.start()])
        j = m.end()
        if j < len(tex) and tex[j] == "{":
            inner, k = _balanced(tex, j)
        else:
            mm = re.match(r"-?[A-Za-z0-9]", tex[j:])
            if not mm:
                out.append(tex[m.start():j])
                i = j
                continue
            inner, k = mm.group(0), j + 1
        out.append(BS + "exp(" + inner + ")")
        i = k
    out.append(tex[i:])
    return "".join(out)


def clean(tex: str, glossed: set[str]) -> str:
    s = tex.replace(BS + "left", "").replace(BS + "right", "")
    s = re.sub(re.escape(BS) + r"[,;:! ]", " ", s)
    s = re.sub(re.escape(BS) + r"(?:mathrm|mathit|mathsf|boldsymbol|bm)\{([^{}]*)\}", r"\1", s)
    s = euler_to_exp(s, glossed)
    return s.strip()


def parse(tex: str, glossed: set[str] = frozenset()):
    """``(lhs name, rhs)`` with positive symbols named by ``symname``, or ``None``. Needs antlr4 (extra ``latex``)."""
    from sympy.parsing.latex import parse_latex

    e = parse_latex(clean(tex, set(glossed)))
    if not isinstance(e, sp.Equality) or not e.lhs.is_Symbol or not e.rhs.free_symbols:
        return None
    # sympy reads the LaTeX command for pi as a symbol named "pi"; in these definitions it is always the number
    rep = {s: (sp.pi if str(s) == "pi" else sp.Symbol(symname(str(s)) or "x", positive=True)) for s in e.free_symbols}
    lhs, rhs = e.lhs.xreplace(rep), e.rhs.xreplace(rep)
    if not rhs.free_symbols:
        return None
    if lhs in rhs.free_symbols:
        return None
    bad = (sp.Derivative, sp.Integral, sp.Subs)
    if rhs.has(sp.zoo) or rhs.has(sp.nan) or any(rhs.atoms(b) for b in bad) or rhs.atoms(sp.core.function.AppliedUndef):
        return None
    return lhs.name, rhs


# ---- the whole list ------------------------------------------------------------------------------------------------

def build(kinds: dict[str, Kind] | None = None, constants: dict | None = None) -> list[Record]:
    """One record per quantity kind that has a definition holding an equation, with parse and dimension status."""
    from .feynman import DimError, dim_of

    kinds = kinds or load_kinds()
    constants = constants or load_constants()
    index = label_index(kinds, constants)
    records: list[Record] = []
    seen: set[str] = set()
    for kid, k in sorted(kinds.items()):
        if not k.latex:
            continue
        tex = first_equation(k.latex)
        if tex is None:
            continue
        rec = Record(kid, tex)
        records.append(rec)
        gl = gloss_pairs(k.latex)
        rec.gloss = {symname(s): p for s, p in gl}
        why = skip_reason(tex)
        if why:
            rec.status = "skip:" + why
            continue
        key = clean(tex, set(rec.gloss))
        if key in seen:
            rec.status = "skip:duplicate"
            continue
        try:
            res = parse(tex, set(rec.gloss))
        except Exception as exc:                      # parser errors are data, not crashes
            rec.status = "fail:" + type(exc).__name__
            continue
        if res is None:
            rec.status = "fail:shape"
            continue
        seen.add(key)
        rec.status = "parsed"
        rec.lhs, rec.rhs = res
        # dimensions
        table, ok = {}, True
        own = dv_tuple(k.dv) if k.dv else (None, "no vector")
        if own[0] is None:
            ok = False
        else:
            table[rec.lhs] = own[0]
        for s in rec.rhs.free_symbols:
            name = s.name
            if name in table:
                continue
            phrase = rec.gloss.get(name)
            dv = lookup(phrase, index) if phrase else None
            t = dv_tuple(dv)[0] if dv else None
            if t is None:
                ok = False
                break
            table[name] = t
        rec.dimensioned = ok
        if ok:
            rec.table = table
            try:
                rec.homogeneous = dim_of(rec.rhs, table) == table[rec.lhs]
            except (DimError, KeyError):
                rec.homogeneous = False
    return records
