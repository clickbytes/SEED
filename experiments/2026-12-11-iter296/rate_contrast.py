import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

previous = Path(__file__).resolve().parents[1] / "2026-12-11-iter295/matrix_moduli.py"
with contextlib.redirect_stdout(StringIO()):
    rows = runpy.run_path(str(previous))["rows"]
for row in rows:
    m = row["e_mu_moduli_meV"]
    ratios = [(a / b) ** 2 for a in m[102] for b in m[120]]
    assert max(map(abs, row["moduli_difference_102_minus_120_meV"]["ee"])) < 1e-9
    print(json.dumps({"r": row["r"], "abs_e_mu_meV": {k: v[0] for k, v in m.items()},
                      "rate_102_over_120": [min(ratios), max(ratios)]}))
