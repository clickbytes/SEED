"""Check which absolute mass observables retain an alignment label."""
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
M3 = math.sqrt(2.514e-3) * 1000


def masses(ratio, solar, reactor):
    m2 = M3 * math.sqrt(ratio)
    return {"sum_meV": m2 + M3,
            "m_beta_meV": math.hypot(m2 * math.sqrt(solar * (1-reactor)),
                                     M3 * math.sqrt(reactor))}


def read(round_number, file_name):
    return json.loads((ROOT / f"2026-12-11-iter{round_number}" / file_name)
                      .read_text(encoding="utf-8-sig"))


rows = []
for iteration, file_name in [(221, "output-midpoint.txt"), (222, "output-boundary.txt"),
                             (223, "output-handoff.txt")]:
    result = read(iteration, file_name)
    witnesses = result["witnesses"] if "witnesses" in result else [hit["midpoint"] for hit in result["hits"]]
    for row in witnesses:
        rows.append({"iteration": iteration, "alignment": row["alignment"], "target_passed": row["passes"],
                     **masses(row["physical"][5], row["solar"], row["observables"][3])})
for row in read(219, "results.json")["alignments"]:
    solar, _, reactor = row["independent_forward"]["mixing_angles"]
    rows.append({"iteration": 219, "alignment": row["alignment"], "target_passed": row["best"]["passes"],
                 **masses(row["best"]["physical_inputs"][5], solar, reactor)})
common = masses(0.0308, 0.313327647643914, 0.022704571847521)
print(json.dumps({"m3_meV": M3, "mass_sum_meV_range": [masses(r, 0, 0)["sum_meV"] for r in (0.029, 0.0308)],
                  "shared_input_control": common, "saved_solutions": rows}, indent=2))
