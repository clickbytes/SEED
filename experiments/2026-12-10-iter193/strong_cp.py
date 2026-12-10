"""Fit the CSD2 benchmark when the charged-lepton correction is CP conserving."""

import json
import math
import runpy
from pathlib import Path


FIT = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter181" / "joint_fit.py"))


def distance(row):
    angle = math.degrees(row["inputs"][4])
    return min(abs(angle-centre) for centre in (0,180,360))


if __name__ == "__main__":
    seeds = range(18101,18105)
    output = {}
    for alignment,name in enumerate(("102","120")):
        free = [FIT["optimize"](alignment,seed,match_width=0.02) for seed in seeds]
        assert all(row["gate"]<=1 for row in free)
        fixed = {str(phase): [FIT["optimize"](alignment,seed,match_width=0.02,
                                             fixed_gamma=math.radians(phase))
                              for seed in seeds] for phase in (0,180)}
        near = [FIT["optimize"](alignment,seed,match_width=0.02,gamma_distance=True)
                for seed in seeds]
        nearest = min((row for row in near if row["gate"]<=1),key=distance)
        output[name] = {"free":free,"fixed":fixed,"closest":nearest,
                        "closest_degrees":distance(nearest)}
    print(json.dumps(output,indent=2))
