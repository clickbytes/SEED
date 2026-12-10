"""Reproduce the registered quark alpha decision band checks."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


MODEL = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter191" / "run_texture.py"))
TEXTURE = MODEL["TEXTURE"]
CENTRE = MODEL["TARGET"]
WIDTH = np.r_[TEXTURE["PRIOR"]["WIDTH"],TEXTURE["YUKAWA_WIDTH"]]
BAND = (88.4,89.3)


def summary(sample, sign):
    results,_ = TEXTURE["decode"](sample[:,:3],sample[:,3:6],sign)
    alpha = results[:,0]
    endpoints = sample[[alpha.argmin(),alpha.argmax()]]
    return [float(alpha.min()),float(alpha.max())],endpoints


if __name__ == "__main__":
    rng = np.random.default_rng(19201)
    corners = np.array(list(product((-1,1),repeat=6)))
    noise = rng.uniform(-1,1,(4096,6))
    sample = CENTRE[:6]+3*WIDTH*np.vstack((corners,noise))
    global_values = []
    rows = []
    for sign in product((1,-1),repeat=2):
        bounds,endpoints = summary(sample,sign)
        targets = np.vstack((CENTRE[:6],endpoints,sample[len(corners):len(corners)+8]))
        for scale in (1e12,1e16):
            fit_values = []
            seed = None
            for point in targets:
                target = np.r_[point,CENTRE[6:]]
                seed,coarse = MODEL["shoot"](scale,sign,128,seed,target)
                seed,fine = MODEL["shoot"](scale,sign,256,seed,target)
                delta = abs(coarse["alpha"]-fine["alpha"])
                assert delta < 0.001
                fit_values.append({"target":target.tolist(),"rk_step_difference":delta,**fine})
            run_bounds = [min(v["alpha"] for v in fit_values),max(v["alpha"] for v in fit_values)]
            global_values.extend(bounds+run_bounds)
            rows.append({"scale":scale,"sign":sign,"mz_range":bounds,
                         "transported_range":run_bounds,"fits":fit_values})
    print(json.dumps({"band":BAND,"global_sample_range":[min(global_values),max(global_values)],
                      "passed":BAND[0]<=min(global_values)<=max(global_values)<=BAND[1],
                      "rows":rows},indent=2))
