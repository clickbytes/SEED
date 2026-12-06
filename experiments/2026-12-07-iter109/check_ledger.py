"""Checks on the ledger: feature frequencies, keyword-rule agreement with the hand classification, 20 random rows for re-reading."""
import csv, random, re
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[2]
rows = list(csv.DictReader(open(ROOT / "docs/history/ledger.csv", encoding="utf-8")))
print("frequency of the registered mechanical features (rows 1-108):")
for k in ("gate", "null", "independent", "planted", "post_hoc", "erratum"):
    print(f"  {k:12s} {sum(r[k] == 'True' for r in rows):3d} of {len(rows)}")
def report(i):
    f = ROOT / "docs/iterations" / (f"iter-{i:02d}-report.md" if i < 100 else f"iter-{i}-report.md")
    return f.read_text(encoding="utf-8") if f.exists() else ""
def rule(i):
    t = report(i).lower()
    if not t: return "none"
    if re.search(r"withdrawn|narrowed|erratum|retract", t): return "corrected"
    if re.search(r"not met|gate not|\*\*fail", t): return "gate_failed"
    if re.search(r"no match|none found|negative|no source", t): return "negative"
    return "other"
agree = Counter(); dis = []
for r in rows:
    i = int(r["iter"]); k = rule(i); h = r["outcome"]
    if k == "other": continue
    ok = (k == h) or (k == "negative" and h == "negative")
    agree[ok] += 1
    if not ok: dis.append((i, h, k))
print(f"\nkeyword rule vs hand classification, rows where the rule fires: agree {agree[True]}, disagree {agree[False]} ({agree[True]/(agree[True]+agree[False]):.0%})")
print("rows where the rule fires on 'corrected' (a mention of withdrawn/narrowed/erratum anywhere in the report):", sum(rule(int(r['iter'])) == 'corrected' for r in rows), "of which hand-classified corrected:", sum(rule(int(r['iter'])) == 'corrected' and r['outcome'] == 'corrected' for r in rows))
rng = random.Random(20261207)
sample = sorted(rng.sample(range(1, 109), 20))
print("\n20 random rows to re-read:", sample)
open(Path(__file__).parent / "reread.txt", "w", encoding="utf-8").write("\n".join(f"##### {i} | {rows[i-1]['outcome']} | {rows[i-1]['trigger']} | {rows[i-1]['catcher']} | {rows[i-1]['claim_survives']}\n" + "\n".join(report(i).split("\n")[:28]) for i in sample))
