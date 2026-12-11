import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
previous = root / "2026-12-11-iter305"
rows = json.loads((previous / "output-reactor.txt").read_text(encoding="utf-8-sig"))
warm = next(row for row in rows if row["reactor_sin2"] == .02157)["crossings"][0]["trials"]
with contextlib.redirect_stdout(StringIO()):
    scan = runpy.run_path(str(previous / "reactor_scan.py"),
        init_globals={"archived_warm": warm,
                      "reactor_points": (.02115, .02135, .0218, .0220, .0222)})
for row in scan["rows"]:
    for crossing in row["crossings"]:
        atm = crossing["target"]["atmospheric_eV2"]
        sol = crossing["target"]["solar_eV2"]
        crossing["splitting_boxes_1error"] = {
            "IC23+JUNO": .002503 <= atm <= .002547 and .0000738 <= sol <= .0000762,
            "IC24+JUNO": .002491 <= atm <= .002532 and .0000738 <= sol <= .0000762,
        }
print(json.dumps(scan["rows"], indent=2))
