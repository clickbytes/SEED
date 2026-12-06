"""Consistency audit of the documentation: probe ids, plan/report pairs, experiment outputs, markdown links.

Run: python scripts/audit_docs.py   (exit 1 on any problem)
"""
from __future__ import annotations

import re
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
    for d in sorted((ROOT / "experiments").glob("2026-12-06-iter*")):
        if not list(d.glob("output*.txt")):
            problems.append(f"{d.name} has no output file")
    for md in list(ROOT.glob("findings/*.md")) + list(ROOT.glob("docs/*.md")) + list(ROOT.glob("docs/iterations/*.md")) + [ROOT / "README.md"]:
        for m in re.finditer(r"\]\(([^)#\s]+\.md)", md.read_text(encoding="utf-8")):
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
    return problems


if __name__ == "__main__":
    found = audit()
    print("\n".join(found) if found else "documentation audit: clean")
    sys.exit(1 if found else 0)
