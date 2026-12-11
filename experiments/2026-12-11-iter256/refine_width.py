"""Reproduce the 255 interval procedure at one additional width."""
import json
import runpy
from pathlib import Path

prior = Path(__file__).resolve().parents[1] / "2026-12-11-iter255" / "adaptive.py"
procedure = runpy.run_path(str(prior))
print(json.dumps(procedure["certify"](0.875), indent=2))
