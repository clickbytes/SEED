"""Extract and parse equations from Wikipedia 'List of equations' pages (external source)."""
from __future__ import annotations
import json, re, sys, glob, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, r"C:/Users/ppotepa/AppData/Local/Temp/claude/s/174416614206/scratchpad/pk")
import sympy as sp
from sympy.parsing.latex import parse_latex

B = chr(92)
WORDS = ["nabla", "partial", "int", "oint", "sum", "prod", "times", "hat", "vec", "dot", "ddot", "langle", "rangle", "operatorname", "det", "lim", "begin", "text", "Delta", "delta", "mathcal", "otimes", "bra", "ket", "mathrm{d}", "left|", "cdot"]
def skip(tex):
    if (B + B) in tex:
        return True
    return any((B + w) in tex for w in WORDS if w != "cdot") or ("cdot" in tex and "mathbf" in tex and tex.count("mathbf") > 2)
def clean(s):
    s = re.sub(re.escape(B) + "(mathbf|boldsymbol|mathit|mathrm|bm|vec|mathsf)" + "{([^{}]*)}", lambda m: m.group(2), s)
    s = re.sub("{([^{}]*)" + re.escape(B) + "over([^{}]*)}", lambda m: B + "frac{" + m.group(1) + "}{" + m.group(2) + "}", s)
    s = re.sub("{([^{}]*)" + re.escape(B) + "over([^{}]*)}", lambda m: B + "frac{" + m.group(1) + "}{" + m.group(2) + "}", s)
    s = s.replace(B + "hbar", B + "xi").replace(B + "varepsilon", B + "epsilon").replace(B + "varphi", B + "phi")
    s = re.sub(re.escape(B) + "[,;:! ]", " ", s)
    s = s.replace(B + "left", "").replace(B + "right", "")
    return s.strip()

def fix_symbol_names(ex):
    rep = {s: sp.Symbol("hbar" if str(s) == "xi" else re.sub(r"[^A-Za-z0-9_]", "", str(s)) or "x", positive=True) for s in ex.free_symbols}
    return ex.xreplace(rep)

out = []; stats = dict(math=0, eq=0, skipped=0, parsed=0, fail=0)
seen = set()
for f in sorted(glob.glob("../../data/wikipedia/*.json")):
    page = json.load(open(f, encoding="utf-8"))["parse"]
    for m in re.finditer(r"<math[^>]*>(.*?)</math>", page["wikitext"], re.S):
        tex = m.group(1).strip()
        stats["math"] += 1
        if "=" not in tex or tex.count("=") != 1 or tex in seen:
            continue
        seen.add(tex)
        stats["eq"] += 1
        if re.search(r"(_\{[A-Za-z]{2,}\})|(_[A-Za-z]{2,})|mathrm\{[A-Za-z]{2,}\}|text|mathsf|mbox", tex):
            stats["skipped"] += 1
            continue
        if skip(tex):
            stats["skipped"] += 1
            continue
        try:
            e = parse_latex(clean(tex))
        except Exception:
            stats["fail"] += 1
            continue
        if not isinstance(e, sp.Equality) or not e.rhs.free_symbols or not e.lhs.is_Symbol:
            stats["fail"] += 1
            continue
        names = {str(x) for x in (e.lhs.free_symbols | e.rhs.free_symbols)}
        if any(len(re.sub(r"_.*", "", n)) > 7 or n in ("over", "dover", "text", "mathbf") for n in names):
            stats["fail"] += 1
            continue
        out.append({"page": f.replace(B, "/").split("/")[-1][:-5], "tex": tex, "lhs": str(fix_symbol_names(e.lhs)), "rhs": str(fix_symbol_names(e.rhs))})
        stats["parsed"] += 1
json.dump(out, open("equations-wikipedia.json", "w", encoding="utf-8"), indent=1)
print(stats)
for r in out[:30]:
    print(r["page"][:22], "|", r["lhs"], "=", r["rhs"][:60])
