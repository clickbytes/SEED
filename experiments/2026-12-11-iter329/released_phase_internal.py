"""Use the fixed-normalization dual-equality verifier at two released phases."""
import contextlib
import io
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter318/fixed_normalization_internal.py"))
solve = prior["solve"]
rows = json.loads((ROOT / "2026-12-11-iter325/output-extended.txt")
                  .read_text(encoding="utf-8-sig"))


results = []
for block in rows:
    target = block.get("target", {})
    phase = target.get("delta_deg")
    if phase not in (256.25,257.5):
        continue
    assert target["atmospheric_eV2"]==.002514 and target["solar_eV2"]==.000075
    first = [x for x in block["trials"] if x["verified"] and x["alignment"]==102]
    second = sorted((x for x in block["trials"] if x["verified"] and x["alignment"]==120),
                    key=lambda x:x["loss"])[:2]
    trials = [solve(block,min((x for x in first if x["signs"]==p["signs"]),
                              default=min(first,key=lambda x:x["loss"]),key=lambda x:x["loss"]),p)
              for p in second]
    results.append({"phase_deg":phase,"reactor_sin2":block["reactor_sin2"],"target":target,"trials":trials})
assert len(results)==2
print(json.dumps(results,indent=2))
