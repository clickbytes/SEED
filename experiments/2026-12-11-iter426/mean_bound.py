from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/"2026-12-11-iter425/rank_two_bound.py"),
               init_globals=dict(mean_square=True))
