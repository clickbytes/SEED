"""Published S3 texture, probe 208. Run --control for the historical instrument check."""
import argparse
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

EXPERIMENTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPERIMENTS / "2026-12-10-iter167"))
from masked_search import random_search
from flavour_rl import ANGLE_ERRORS, CENTRAL_ANGLES, CENTRAL_MASSES, MASS_ERRORS

REFERENCE_Z = 81 / 32


def rotation(masses, z):
    """Solve B² = Z(delta - D)²; the physical branch connects to delta=0 at Z=0."""
    x, y = masses[:2] / masses[2]
    gap = y-x
    z = np.asarray(z)
    lo, hi = np.zeros_like(z, dtype=float), np.full_like(z, gap, dtype=float)
    for _ in range(56):
        middle = (lo+hi)/2
        b_squared = middle*(1+gap-middle-x*y/(1-middle))
        above = b_squared > z*(middle-gap)**2
        lo = np.where(above, lo, middle)
        hi = np.where(above, middle, hi)
    delta = (lo+hi)/2
    matrix = np.zeros(z.shape+(3,3))
    matrix[...,0,1] = matrix[...,1,0] = np.sqrt(x*y/(1-delta))
    matrix[...,1,1] = delta-gap
    matrix[...,1,2] = matrix[...,2,1] = np.sqrt(z)*(delta-gap)
    matrix[...,2,2] = 1-delta
    values, vectors = np.linalg.eigh(matrix)
    if np.max(abs(values-[-y,x,1])) >= 1e-10:
        raise ArithmeticError("Signed spectrum outside tolerance")
    return vectors[..., :, [1,0,2]], delta


def components(masses, z):
    up, du = rotation(masses[0], z)
    down, dd = rotation(masses[1], z)
    real = up[...,0,:,None]*down[...,0,None,:]
    phased = up[...,1:,:].swapaxes(-1,-2) @ down[...,1:,:]
    return real, phased, (du, dd)


def readout(ckm):
    mod = abs(ckm)
    us, cb, ub = mod[...,0,1], mod[...,1,2], mod[...,0,2]
    c13 = np.sqrt(1-ub**2)
    return np.stack((us/c13, cb/c13, ub/cb), axis=-1)


def frozen(masses):
    real, phased, _ = components(masses, REFERENCE_Z)
    return readout(real + 1j*phased)


def control():
    masses = np.array([[.000032,.0044,1],[.0015,.034,1]])
    real, phased, deltas = components(masses, REFERENCE_Z)
    ckm = real + 1j*phased
    modulus = abs(ckm[[0,1,0],[1,2,2]])
    np.testing.assert_allclose(deltas,[.000048,.00228],rtol=.02)
    if np.any(abs(modulus-[.221,.040,.0034]) > [.001,.001,.00015]):
        raise ArithmeticError("Failed the three historical mixing benchmarks")
    np.testing.assert_allclose(ckm @ ckm.conj().T,np.eye(3),atol=1e-10,rtol=0)
    return dict(deltas=list(map(float,deltas)), us_cb_ub=modulus.tolist())


def comparisons(bounds):
    return {name: bool(bounds[1]>=centre-3*error and bounds[0]<=centre+3*error)
            for name,centre,error in (("Lambda_b",.079,np.hypot(.004,.004)),("Belle_GGOU",.101,.007))}


def fit():
    z = np.linspace(0,10,4097)
    real, phased, _ = components(CENTRAL_MASSES, z)
    constant = real**2 + phased**2
    linear = 2*real*phased
    target_squared = CENTRAL_ANGLES[0]**2
    numerator = target_squared*(1-constant[:,0,2])-constant[:,0,1]
    denominator = linear[:,0,1] + target_squared*linear[:,0,2]
    if np.any((denominator==0) & (numerator==0)):
        raise ArithmeticError("Non-identifiable phase at a grid point")
    cosine = np.divide(numerator,denominator,where=denominator!=0,out=np.full_like(z,np.inf))
    feasible = np.flatnonzero(abs(cosine)<=1)
    if not len(feasible):
        return dict(feasible=0)
    phi = np.arccos(cosine[feasible])
    ckm = real[feasible] + np.exp(1j*phi[:,None,None])*phased[feasible]
    # Z=0 gives no third-family mixing. Its R is undefined; s23 still rejects it.
    with np.errstate(divide="ignore", invalid="ignore"):
        s12, s23, ratio = readout(ckm).T
    np.testing.assert_allclose(s12,CENTRAL_ANGLES[0],atol=1e-12,rtol=0)
    residual = abs(s23-CENTRAL_ANGLES[1])/ANGLE_ERRORS[1]
    local_indices = np.arange(len(feasible))
    trials = {}
    for label, learn in (("policy",True),("uniform",False)):
        trials[label] = [dict(zip(("calls","hit"), random_search(local_indices,residual.__getitem__,
                                seed,512,learn,threshold=1))) for seed in range(16900,16908)]
    best = int(np.argmin(residual))
    selected = residual <= 3
    result = dict(feasible=len(feasible), accepted=int(selected.sum()), z_best=z[feasible[best]],
                  phi_best_deg=np.degrees(phi[best]), best_error=residual[best], trials=trials)
    if selected.any():
        bounds = [float(ratio[selected].min()), float(ratio[selected].max())]
        result.update(ratio=bounds, overlap=comparisons(bounds))
    return result


def run():
    checked = control()
    centre = frozen(CENTRAL_MASSES)
    corners = [frozen(CENTRAL_MASSES + np.reshape(s,(2,3))*MASS_ERRORS)
               for s in product((-1,1), repeat=6)]
    values = np.vstack((centre,corners))
    bounds = [values.min(axis=0).tolist(),values.max(axis=0).tolist()]
    mt_masses_gev = np.array([[.00118,.594,161.98],[.00256,.05090,2.702]])
    return dict(control=checked, names=["s12","s23","abs(Vub/Vcb)"], mz=centre.tolist(),
                mt_check=frozen(mt_masses_gev).tolist(), mz_corner_bounds=bounds,
                frozen_overlap=comparisons([bounds[0][2],bounds[1][2]]), free=fit())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control",action="store_true")
    args = parser.parse_args()
    print(json.dumps(control() if args.control else run(), indent=2, allow_nan=False))
