"""Consistency audit of the documentation: probe ids, plan/report pairs, experiment outputs, markdown links.

Run: python scripts/audit_docs.py   (exit 1 on any problem)
"""
from __future__ import annotations

import re
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def audit() -> list[str]:
    problems: list[str] = []
    rows = [l for l in (ROOT / "experiments/probes.md").read_text(encoding="utf-8").split("\n") if re.match(r"^\| \d{3} \|", l)]
    ids = [int(l[2:5]) for l in rows]
    if sorted(ids) != list(range(1, max(ids) + 1)):
        problems.append(f"probe ids not contiguous or duplicated: {sorted(set(range(1, max(ids) + 1)) - set(ids))}")
    plans = {int(m.group(1)) for f in (ROOT / "docs/iterations").glob("iter-*.md") if (m := re.fullmatch(r"iter-(\d+)\.md", f.name))}
    reports = {int(m.group(1)) for f in (ROOT / "docs/iterations").glob("iter-*-report.md") if (m := re.fullmatch(r"iter-(\d+)-report\.md", f.name))}
    for i in sorted(plans - reports):
        problems.append(f"iteration {i} has a plan and no report")
    # every dated experiment folder must hold its output (widened after an external review: it covered 2026-12-06 only)
    exempt = {"2026-12-07-iter120": "Wikidata query results are quoted in the report; the query scripts are kept, their responses were not saved"}
    for d in sorted(p for p in (ROOT / "experiments").glob("20*-*") if p.is_dir()):
        if d.name in exempt:
            continue
        outputs = ("*.txt", "*.csv", "output*.json", "results.json", "*-results.json")
        if not any(any(d.glob(pattern)) for pattern in outputs):
            problems.append(f"{d.name} has no output file")
    for md in list(ROOT.glob("findings/*.md")) + list(ROOT.glob("docs/*.md")) + list(ROOT.glob("docs/iterations/*.md")) + [ROOT / "README.md"]:
        for m in re.finditer(r"\]\(([^)#\s]+\.md)", md.read_text(encoding="utf-8")):
            if m.group(1).startswith(("http://", "https://")):
                continue  # a link to another repository of the lab is not a file of this one
            if not (md.parent / m.group(1)).resolve().exists():
                problems.append(f"{md.relative_to(ROOT)}: broken link {m.group(1)}")
    idx = (ROOT / "docs/README.md").read_text(encoding="utf-8")
    for md in sorted((ROOT / "docs").glob("*.md")):
        if md.name != "README.md" and md.name not in idx:
            problems.append(f"docs/{md.name} is not listed in docs/README.md")
    fidx = (ROOT / "findings/README.md").read_text(encoding="utf-8")
    for md in sorted((ROOT / "findings").glob("F*.md")):
        if md.name not in fidx:
            problems.append(f"findings/{md.name} is not listed in findings/README.md")
    problems += report_path_problems(ROOT / "docs/report.md")
    problems += runpy.run_path(str(ROOT / "scripts/check_research_round.py"))["check"]()
    return problems


def report_path_problems(report: Path) -> list[str]:
    """Every experiments/... path named in the report must exist (added in iteration 126)."""
    out: list[str] = []
    if not report.exists():
        return [f"{report.name} is missing"]
    for m in sorted(set(re.findall(r"experiments/[A-Za-z0-9_./-]+", report.read_text(encoding="utf-8")))):
        path = ROOT / m.rstrip(".,;:)")
        if not path.exists():
            out.append(f"{report.name}: path {m} does not exist")
    return out


if __name__ == "__main__":
    found = audit()
    print("\n".join(found) if found else "documentation audit: clean")
    sys.exit(1 if found else 0)
