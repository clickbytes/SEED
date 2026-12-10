"""Check mapped research rounds, mirrored agent instructions and release metadata."""

import argparse
import re
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROUND = re.compile(r"^\| (\d+) \| (\d+) \| (T\d+) \| (complete|paused) \| .*")


def check(iteration=None):
    problems = []
    read = lambda rel: (ROOT / rel).read_text(encoding="utf-8")
    for instructions in ("AGENTS.md", "CLAUDE.md"):
        if not (ROOT / instructions).is_file():
            return [f"{instructions} is missing"]
    if read("AGENTS.md") != read("CLAUDE.md"):
        problems.append("AGENTS.md and CLAUDE.md disagree")
    version = tomllib.loads(read("pyproject.toml"))["project"]["version"]
    if f'__version__ = "{version}"' not in read("src/seed/__init__.py"):
        problems.append("package versions disagree")
    release = ".".join(version.split(".")[:2])
    changelog = read("docs/CHANGELOG.md")
    if not re.search(rf"^## v{re.escape(release)}\b", changelog, re.MULTILINE):
        problems.append(f"v{release} is missing from the changelog")

    content = read("docs/research-map.md")
    leads = re.findall(r"^\| (T\d+) \|", content, re.MULTILINE)
    if not leads or len(leads) != len(set(leads)):
        problems.append("the research map needs unique lead identifiers")
    entries = [m.groups() for line in content.splitlines() if (m := ROUND.match(line))]
    numbers = [int(entry[0]) for entry in entries]
    if not numbers or len(numbers) != len(set(numbers)):
        problems.append("the research map needs unique mapped rounds")
    if iteration is not None and iteration not in numbers:
        problems.append(f"iteration {iteration} is missing from the research map")
    probes = read("experiments/probes.md")
    for number, probe, lead, status in entries:
        if iteration is not None and int(number) != iteration:
            continue
        prefix = f"iteration {number}"
        plan = ROOT / f"docs/iterations/iter-{number}.md"
        report = ROOT / f"docs/iterations/iter-{number}-report.md"
        if lead not in leads:
            problems.append(f"{prefix} references unknown lead {lead}")
        if not plan.is_file() or not report.is_file():
            problems.append(f"{prefix} needs a plan and report")
            continue
        contents = report.read_text(encoding="utf-8")
        if f"\nStatus: {status}\n" not in contents:
            problems.append(f"{prefix} status differs between map and report")
        if not any(row.startswith(f"| {probe} |") and report.name in row for row in probes.splitlines()):
            problems.append(f"{prefix} needs a linked probe {probe}")
        if report.name not in changelog:
            problems.append(f"{prefix} is missing from the changelog")
        if status == "paused":
            if "\nNext action:" not in contents:
                problems.append(f"{prefix} needs a resumption action")
            continue
        command = re.search(r"Reproduce with `python ([^ `]+\.py)`", contents)
        output = re.search(r"\[Full output\]\(([^)]+)\)", contents)
        if not command or not (ROOT / command[1]).is_file():
            problems.append(f"{prefix} needs an existing reproduction script")
        if not output or not (report.parent / output[1]).is_file():
            problems.append(f"{prefix} needs an existing saved output")
    return problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("iteration", nargs="?", type=int)
    args = parser.parse_args()
    found = check(args.iteration)
    print("\n".join(found) if found else "research round audit: clean")
    sys.exit(bool(found))
