from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/"2026-12-11-iter392/refined.py"),
               init_globals=dict(phase_cap=(58.5,.561),additional_refinement=True))
