import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
targets = [(solar,scale,0.) for solar in (.0000748,.0000752) for scale in (.002503,.002530)]
with contextlib.redirect_stdout(StringIO()):
    scan = runpy.run_path(str(root / "2026-12-11-iter353/atmospheric_edges.py"),
                         init_globals={"targets":targets})
rows = scan["rows"]
p = scan["p"]["c"]
base = {-1:p["read"](332,"output-phase-edge.txt")[2]["target"]["delta_deg"],
         1:p["read"](337,"output-edge.txt")[2]["target"]["delta_deg"]}
solar_rows = p["read"](350,"output-edges.txt")
atm_rows = p["read"](353,"output-atmospheric-edges.txt")
for row in rows:
    if "target" not in row:
        continue
    side, k = row["side"],row["target"]
    a = next(s["target"]["delta_deg"] for s in solar_rows
        if s["side"]==side and not s["inset"] and abs(s["target"]["solar_eV2"]-k["solar_eV2"])<1e-14)
    b = next(s["target"]["delta_deg"] for s in atm_rows
        if s["side"]==side and not s["inset"] and s["target"]["atmospheric_eV2"]==k["atmospheric_eV2"])
    row["additive_prediction_deg"] = a+b-base[side]
    row["interacting_residual_deg"] = k["delta_deg"]-row["additive_prediction_deg"]
print(json.dumps(rows,indent=2))
