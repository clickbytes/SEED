"""Iteration 121: feasibility of the QUDT quantity-kind vocabulary as a second source. Counts only; no finding is tested.

Usage: python -I qudt121.py path/to/VOCAB_QUDT-QUANTITY-KINDS-ALL.ttl
The file is downloaded data: it is read as text and nothing in it is evaluated.
"""
import collections
import re
import sys

BS = chr(92)                                    # one backslash, written this way so no escaping layer can change it
txt = open(sys.argv[1], encoding="utf-8").read()
blocks = re.split(r"\n(?=quantitykind:[A-Za-z0-9_-]+\s*\n?\s+a )", txt)
items = {}
for b in blocks:
    m = re.match(r"quantitykind:([A-Za-z0-9_-]+)", b)
    if not m or "qudt:QuantityKind" not in b:
        continue
    labels = [l.lower() for l in re.findall(r'rdfs:label "([^"]+)"', b)]
    alt = [l.lower() for l in re.findall(r'skos:(?:altLabel|prefLabel) "([^"]+)"', b)]
    dv = re.search(r"qudt:hasDimensionVector qkdv:([A-Za-z0-9-]+)", b)
    i = b.find('qudt:latexDefinition "')
    latex = None
    if i >= 0:                                  # read the quoted literal by hand: a quote preceded by a backslash does not end it
        j = i + len('qudt:latexDefinition "')
        out = []
        while j < len(b):
            ch = b[j]
            if ch == BS and j + 1 < len(b):
                out.append(b[j + 1] if b[j + 1] in ('"', BS) else ch + b[j + 1])
                j += 2
                continue
            if ch == '"':
                break
            out.append(ch)
            j += 1
        latex = "".join(out)
    items[m.group(1)] = dict(labels=labels + alt, dv=dv.group(1) if dv else None, latex=latex)

n_dv = sum(1 for v in items.values() if v["dv"])
n_lx = sum(1 for v in items.values() if v["latex"])
print(f"quantity kinds: {len(items)}; with a dimension vector: {n_dv}; with a LaTeX definition: {n_lx}")

label2dv = {}
for k, v in items.items():
    camel = re.sub(r"(?<!^)(?=[A-Z])", " ", k).lower()
    for l in v["labels"] + [camel]:
        label2dv.setdefault(l.strip(), v["dv"])


def norm(s):
    s = re.sub(r"\s+", " ", s.strip().lower())
    return re.sub(r"^(the|a|an) ", "", s).strip(" .,;")


WHERE = re.compile(r"\$([^$]{1,40})\$\s+(?:is|are|denotes|represents)\s+(?:the |an |a )?(.+?)(?=,|;|\.(?:\s|$)| and \$|$)")
n_eq = n_where = fully = sym_total = sym_mapped = with_pi = 0
unmapped = collections.Counter()
sizes, rows = [], []
for k, v in items.items():
    lx = v["latex"]
    if not lx:
        continue
    maths = re.findall(r"\$([^$]+)\$", lx) or [lx]
    eqs = [m for m in maths if "=" in m]
    if not eqs:
        continue
    n_eq += 1
    with_pi += (BS + "pi") in eqs[0]
    ws = WHERE.findall(lx)
    if not ws:
        rows.append((k, 0, 0))
        continue
    n_where += 1
    ok = 0
    for sym, phrase in ws:
        p = norm(phrase)
        sym_total += 1
        cand = [p, re.sub(r"^(local|mean|average|total) ", "", p), p.split(" of ")[0], p.split(" in ")[0], p.split(" for ")[0]]
        if any(c in label2dv for c in cand):
            ok += 1
            sym_mapped += 1
        else:
            unmapped[p[:40]] += 1
    sizes.append(len(ws))
    fully += ok == len(ws)
    rows.append((k, len(ws), ok))

print(f"definitions holding an equation: {n_eq}; of these with a 'where $x$ is ...' gloss: {n_where}; equations with pi: {with_pi}")
print(f"glossed symbols: {sym_total}; mapped mechanically to a quantity kind (hence a dimension): {sym_mapped} ({sym_mapped / max(1, sym_total):.0%})")
print(f"equations whose glossed symbols all map (the defined quantity has its own dimension vector): {fully}")
ge90 = sum(1 for k, n, ok in rows if n and ok / n >= 0.9)
print(f"equations with at least 90% of glossed symbols mapped: {ge90}; equations without any gloss: {sum(1 for k, n, ok in rows if n == 0)}")
print(f"median glossed symbols per equation: {sorted(sizes)[len(sizes) // 2] if sizes else 0}")
print("most frequent unmapped glosses:", unmapped.most_common(12))
dims = collections.Counter(items[k]["dv"] for k, n, ok in rows)
print(f"distinct dimension vectors among the defined quantities with an equation: {len(dims)}")

# A proxy for what a formula parser can read, without parsing: equations free of calculus, vector and phasor notation.
HARD = [BS + t for t in ("int", "partial", "sum", "lim", "nabla", "vec", "mathbf", "underline", "overline", "hat", "bar", "dot",
                         "prime", "times", "oint", "prod", "Delta", "delta", "mathrm{d}", "langle", "text")]
HARD += ["grad", " div ", "rot ", "curl", "d}{d", "dt", "dx", "dV", "dA", "ds", "dm", "dQ", "dE", "dN", "'", "(t)", "|"]
plain = [k for k, n, ok in rows if not any(h in (re.findall(r"\$([^$]+)\$", items[k]["latex"]) or [items[k]["latex"]])[0] for h in HARD)]
full = {k for k, n, ok in rows if n and ok == n}
print(f"equations free of calculus, vector, phasor and time-dependence notation (first formula of the definition): {len(plain)} of {len(rows)}")
print(f"  of these, with every glossed symbol mapped to a dimension: {len(full & set(plain))}; with pi: "
      f"{sum(1 for k in plain if (BS + 'pi') in items[k]['latex'])}")
