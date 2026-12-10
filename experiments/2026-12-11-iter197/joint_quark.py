"""Reproduce the expanded and held-out compatibility screen."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
SHARED = runpy.run_path(str(ROOT / "2026-12-11-iter196" / "shared_factor.py"))
PAST = json.loads((ROOT / "2026-12-11-iter196" / "output-shared.txt").read_text())
SEEDS = range(19601,19605)
OBSERVED = np.array([84.1,68,0.207])
ERROR_LOW = np.array([3.0,4,np.hypot(0.001,0.003)])
ERROR_HIGH = np.array([3.7,4,np.hypot(0.001,0.003)])


def residual(held):
    offset = held-OBSERVED
    return abs(offset)/(2*np.where(offset < 0,ERROR_LOW,ERROR_HIGH))


def joint(data):
    return np.maximum(data[:,0],residual(data[:,13:]).max(axis=1))


def profile(column,sign):
    def objective(data):
        return np.where(data[:,0]<=1,sign*data[:,13+column],1000+data[:,0])
    return objective


def summarize(signs,alignment,up_left,heavy_sign):
    anchor = None
    if signs==(1,1) and alignment==1:
        anchor = min(PAST["fits"]["120"],key=lambda row:row["gate"])["inputs"]
    training = [SHARED["fit"](alignment,seed,up_left,anchor=anchor) for seed in SEEDS]
    best = min(training,key=lambda row:row["gate"])
    profiles = []
    if best["gate"]<=1:
        anchor = best["inputs"]
        for column in range(3):
            reached = []
            for sign in (1,-1):
                trials = [SHARED["fit"](alignment,seed,up_left,profile(column,sign),anchor)
                          for seed in SEEDS]
                found = min((row for row in trials if row["gate"]<=1),
                            key=lambda row:sign*row["held_out"][column])
                reached.append(found)
            profiles.append(reached)
    both = [SHARED["fit"](alignment,seed,up_left,joint,anchor) for seed in SEEDS]
    for row in both:
        held = residual(np.array(row["held_out"]))
        row["held_out_scaled_residuals"] = held.tolist()
        row["joint_gate"] = max(row["gate"],float(held.max()))
    return {"signs":signs,"alignment":("102","120")[alignment],"heavy_mass_sign":heavy_sign,
            "training":training,"profiles":profiles,"joint":both}


if __name__ == "__main__":
    up = SHARED["UP_MODEL"]
    rows = []
    for signs in product((1,-1),repeat=2):
        y,_ = up["decode"](SHARED["CKM_CENTRE"][None,:],up["YUKAWA"][None,:],signs,
                           return_texture=True)
        d = np.linalg.det(y[0])
        assert abs(d.imag)<1e-12
        heavy_sign = int(-np.sign(d.real))
        assert d.real*(-0.25**2)*heavy_sign>0
        left = np.linalg.svd(y[0])[0][:,::-1]
        for alignment in (0,1):
            rows.append(summarize(signs,alignment,left,heavy_sign))
    print(json.dumps(rows,indent=2))
