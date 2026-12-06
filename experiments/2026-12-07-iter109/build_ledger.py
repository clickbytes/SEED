"""Mechanical fields of the history ledger (iteration 109). Writes mechanical.csv and a reading digest."""
import csv, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
IT = ROOT / "docs/iterations"
def read(i, kind):
    for name in ((f"iter-{i:02d}" if i < 100 else f"iter-{i}"),):
        f = IT / (f"{name}-report.md" if kind == "report" else f"{name}.md")
        if f.exists(): return f.read_text(encoding="utf-8")
    return None
RX = {
 "gate": r"gate|written before|written now|written first|registered|pre-regist",
 "null": r"null|relabel|shuffl|permut",
 "independent": r"independent|held-out|frozen|external|wikipedia|authors' units|second corpus|second source|bonus",
 "planted": r"planted|recall",
}
RX_REPORT = {"post_hoc": r"post hoc|post-hoc", "erratum": r"erratum|flaw|\bbug\b|mis-parsed|design error|discarded|\bwrong\b"}
# commit times per iteration
log = subprocess.run(["git", "log", "--format=%cI|%s"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
times = {}
for line in log:
    t, _, s = line.partition("|")
    for m in re.finditer(r"[Ii]ter(?:ation)?s?[- ]0*(\d+)", s):
        times.setdefault(int(m.group(1)), []).append(t)
rows = []
for i in range(1, 109):
    plan, rep = read(i, "plan"), read(i, "report")
    text = (plan or "") + "\n" + (rep or "")
    row = {"iter": i, "plan_file": plan is not None, "report_file": rep is not None}
    for k, rx in RX.items(): row[k] = bool(re.search(rx, text, re.I))
    for k, rx in RX_REPORT.items(): row[k] = bool(rep and re.search(rx, rep, re.I))
    row["commit_time"] = max(times[i])[:16] if i in times else ""
    title = (plan or rep or "").split("\n")[0].lstrip("# ")
    row["title"] = title[:110]
    rows.append(row)
with open(Path(__file__).parent / "mechanical.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
# digest for reading: report sentences that carry verdict words
V = re.compile(r"gate|erratum|withdrawn|narrowed|not met|met\b|result|conclusion|flaw|negative|no match|confirm|retract|survive|fail|not confirmed", re.I)
with open(Path(__file__).parent / "digest.txt", "w", encoding="utf-8") as f:
    for r in rows:
        rep = read(r["iter"], "report")
        f.write(f"\n##### {r['iter']} | {r['title']}\n")
        if rep is None: f.write("(no report)\n"); continue
        n = 0
        for line in rep.split("\n"):
            if V.search(line) and not line.startswith("```") and len(line) > 30:
                f.write("  " + line.strip()[:230] + "\n"); n += 1
                if n >= 7: break
print(len(rows), "rows;", sum(r["report_file"] for r in rows), "with reports;", sum(1 for r in rows if r["commit_time"]), "with commit time")
