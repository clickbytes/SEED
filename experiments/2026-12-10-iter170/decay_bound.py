"""Probe 209: bound |Vub/Vcb| on the signed hierarchical four-zero texture branch."""
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-10-iter166"))
from flavour_rl import CENTRAL_MASSES, MASS_ERRORS

VCB_MIN = .035
PRIMARY = .079
PRIMARY_LOW = PRIMARY - 3*np.hypot(.004,.004)
BELLE_LOW = .101 - 3*.007


def bound_terms(width, kappa):
    low, high = CENTRAL_MASSES-width*MASS_ERRORS, CENTRAL_MASSES+width*MASS_ERRORS
    x, y = high[:,0]/low[:,2], high[:,1]/low[:,2]
    light_over_middle = high[0,0]/low[0,1]
    dmax = kappa*y
    if max(dmax) >= 1:
        raise ValueError("Bounds require deformation strictly below one")
    au, ad = np.sqrt(x*y/(1-dmax))
    k = np.sqrt(light_over_middle)
    c = np.sqrt((1-dmax[0])/(1+light_over_middle))
    h = np.sqrt(dmax[0]/(1-x[0]))
    if ad >= c:
        raise ValueError("No informative rearranged bound")
    constant = (k+ad/c)/(1-ad/c)
    inverse_v = (ad+au)*h/(c-ad)
    return constant, inverse_v


def envelope(width, kappa, v=VCB_MIN):
    constant, inverse_v = bound_terms(width,kappa)
    return constant+inverse_v/v


def first_reachable(target):
    lo, hi = 1., 8.
    if envelope(3,lo) >= target:
        return lo
    if envelope(3,hi) < target:
        return None
    for _ in range(55):
        middle = (lo+hi)/2
        if envelope(3,middle) < target:
            lo = middle
        else:
            hi = middle
    return hi


def eigenvectors(masses, fraction):
    x, y = (masses[:,:2]/masses[:,2:]).T
    delta = fraction*(y-x)
    a = np.sqrt(x*y/(1-delta))
    b = np.sqrt(delta*(1-x-delta)*(1+y-delta)/(1-delta))
    matrix = np.zeros((len(x),3,3))
    matrix[:,0,1] = matrix[:,1,0] = a
    matrix[:,1,2] = matrix[:,2,1] = b
    matrix[:,1,1] = delta-y+x
    matrix[:,2,2] = 1-delta
    values, vectors = np.linalg.eigh(matrix)
    expected = np.column_stack((-y,x,np.ones(len(x))))
    np.testing.assert_allclose(values,expected,rtol=0,atol=1e-12)
    return x,y,delta,a,vectors[:,:,[1,0,2]]


def control():
    rng = np.random.default_rng(17001)
    offset = rng.uniform(-3,3,(4096,2,3))
    masses = np.concatenate((CENTRAL_MASSES+offset*MASS_ERRORS,
                             np.broadcast_to(CENTRAL_MASSES,(4,2,3))))
    fractions = np.vstack((rng.random((4096,2)), list(product((0.,1.),repeat=2))))
    phases = np.exp(1j*rng.uniform(0,2*np.pi,(len(masses),3)))
    x,y,deformation,au,u = eigenvectors(masses[:,0],fractions[:,0])
    _,_,_,ad,d = eigenvectors(masses[:,1],fractions[:,1])
    vmat = u.swapaxes(1,2) @ (phases[:,:,None]*d)
    vub, vcb = vmat[:,0,2], vmat[:,1,2]
    ratio2 = x/y
    k = u[:,1,0]/u[:,1,1]
    c, h = abs(u[:,1,1]),abs(u[:,1,2])
    mask = abs(vcb) >= VCB_MIN
    limit = (np.sqrt(ratio2[mask])+ad[mask]/c[mask]+
             (au[mask]+ad[mask])*h[mask]/(c[mask]*abs(vcb[mask])))/(1-ad[mask]/c[mask])
    ratio = abs(vub[mask]/vcb[mask])
    checks = {
        "k_squared_upper": np.maximum(k*k-ratio2,0),
        "middle_component": abs(c*c-(1-deformation/(1+y))/(1+ratio2)),
        "heavy_component": abs(h*h-deformation/((1+y)*(1-x))),
        "down_first_row": abs(abs(d[:,0,2])-ad*abs(d[:,1,2])),
        "cofactor_triangle": np.maximum(abs(vub-k*vcb)-
              (abs(d[:,0,2])+abs(u[:,0,2])*abs(d[:,2,2]))/c,0),
        "individual_bound": np.maximum(ratio-limit,0),
        "box_bound": np.maximum(ratio-envelope(3,1),0),
    }
    maxima = {name: float(np.max(values)) for name,values in checks.items()}
    if max(maxima.values()) > 1e-10 or not np.any(mask[:4096]):
        raise ArithmeticError(str(maxima))
    return dict(random=4096,endpoint_cases=4,random_passing_v=int(mask[:4096].sum()),
                maximum_violation=maxima)


def main():
    checked = control()
    bounds = [envelope(width,1) for width in range(4)]
    constant, inverse_v = bound_terms(3,1)
    return dict(control=checked,upper_R_for_widths_0_to_3=bounds,
                primary_lower=PRIMARY_LOW,secondary_lower=BELLE_LOW,
                excluded_on_primary=bool(bounds[-1]<PRIMARY_LOW),
                excluded_on_secondary=bool(bounds[-1]<BELLE_LOW),
                v_at_primary_lower=inverse_v/(PRIMARY_LOW-constant),
                necessary_kappa_at_lower=first_reachable(PRIMARY_LOW),
                necessary_kappa_at_central=first_reachable(PRIMARY))


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, allow_nan=False))
