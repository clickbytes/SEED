import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    scan = runpy.run_path(str(root / "2026-12-11-iter334/upper.py"),
        init_globals={"seed_phase":256.25,"phase_nodes":[(25630+25*i)/100 for i in range(11)]})
rows = scan["rows"]
with contextlib.redirect_stdout(StringIO()):
    audit = runpy.run_path(str(root / "2026-12-11-iter306/independent_pair.py"),
        init_globals={"audit_rows":[(r["reactor_sin2"],r) for r in rows if r.get("pair")]})["archive"]
print(json.dumps({"scan":rows,"independent_replay":audit},indent=2))
