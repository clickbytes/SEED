"""Reproduce the conditional information budget of a hypothetical E17 test."""

import json
import math
from pathlib import Path

import numpy as np


SOLAR, ATM, REACTOR = 0.3088, 0.470, 0.02248
CENTRE = 1/6
A = SOLAR*ATM+(1-SOLAR)*(1-ATM)*REACTOR
B = 2*math.sqrt(SOLAR*(1-SOLAR)*ATM*(1-ATM)*REACTOR)
QUADRATURE = {order: np.polynomial.legendre.leggauss(order) for order in (64,128)}


def null_peak(width, order=128):
    lower, upper = [math.acos(max(-1,min(1,(A-t)/B)))
                    for t in (CENTRE-12*width,CENTRE+12*width)]
    nodes, weights = QUADRATURE[order]
    phase = (upper+lower)/2+(upper-lower)*nodes/2
    residual = (A-B*np.cos(phase)-CENTRE)/width
    # Likelihood normalized to one at its peak, on both reflected branches.
    return float((upper-lower)/(2*np.pi) * np.dot(weights,np.exp(-0.5*residual**2)))


def stress_peak(width, endpoints):
    left,right = endpoints
    gaussian_integral = (math.erf((right-CENTRE)/(math.sqrt(2)*width))
                         - math.erf((left-CENTRE)/(math.sqrt(2)*width)))
    return width*math.sqrt(math.pi/2)*gaussian_integral/(right-left)


if __name__ == "__main__":
    prior = Path(__file__).parent.parent / "2026-12-10-iter186" / "output-invariant.txt"
    endpoints = json.loads(prior.read_text())["T_stressed"]
    density = 1/(math.pi*math.sqrt(B**2-(CENTRE-A)**2))
    phase = (np.arange(131072)+0.5)*np.pi/131072
    differences = A-B*np.cos(phase)-CENTRE
    values = {}
    for width in (0.01,0.005,0.001,0.0001):
        baseline = null_peak(width)
        assert math.isclose(baseline,null_peak(width,64),rel_tol=1e-8)
        if width >= 0.001:
            mid = float(np.mean(np.exp(-0.5*(differences/width)**2)))
            assert math.isclose(baseline,mid,rel_tol=1e-8)
        values[str(width)] = {"exact_centre_bits": -math.log2(baseline),
                              "stress_centre_bits": math.log2(stress_peak(width,endpoints)/baseline)}
    crossings = {}
    for count in (1,16,29,207360):
        lo,hi = 1e-12,0.02
        threshold = 1/(1024*count)
        for _ in range(70):
            mid = (lo+hi)/2
            if null_peak(mid) < threshold:
                lo = mid
            else:
                hi = mid
        crossing = (lo+hi)/2
        local = threshold/(math.sqrt(2*math.pi)*density)
        assert math.isclose(crossing,local,rel_tol=1e-5)
        assert math.isclose(null_peak(crossing),null_peak(crossing,64),rel_tol=1e-6)
        crossings[str(count)] = crossing
    print(json.dumps({"reference_density_at_T":density,"centre_bits":values,
                      "sigma_crossings":crossings,
                      "stress_zero_width_centre_bits": -math.log2((endpoints[1]-endpoints[0])*density)},
                     indent=2))
