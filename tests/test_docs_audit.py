import importlib.util
from pathlib import Path


def test_documentation_audit_is_clean():
    path = Path(__file__).resolve().parents[1] / "scripts" / "audit_docs.py"
    spec = importlib.util.spec_from_file_location("audit_docs", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.audit() == []
