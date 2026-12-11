from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
runpy.run_path(str(root / "2026-12-11-iter323/rescue.py"),
               init_globals={"phase_nodes": (256.25,256.5,257.,257.5,258.)})
