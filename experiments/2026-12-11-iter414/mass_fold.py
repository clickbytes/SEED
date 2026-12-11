from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/"2026-12-11-iter413/tangent_contact.py"),
               init_globals=dict(fold_test_offsets=(.001,.004,.016)))
