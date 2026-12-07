import importlib.util
from pathlib import Path


def test_documentation_audit_is_clean():
    path = Path(__file__).resolve().parents[1] / "scripts" / "audit_docs.py"
    spec = importlib.util.spec_from_file_location("audit_docs", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.audit() == []


def test_report_path_check_finds_a_missing_path(tmp_path):
    path = Path(__file__).resolve().parents[1] / "scripts" / "audit_docs.py"
    spec = importlib.util.spec_from_file_location("audit_docs", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fake = tmp_path / "report.md"
    fake.write_text("see `experiments/2026-12-07-iter125/` and `experiments/does-not-exist/`", encoding="utf-8")
    problems = mod.report_path_problems(fake)
    assert len(problems) == 1 and "does-not-exist" in problems[0]
