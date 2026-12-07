"""Fit Hermitian four-zero quark textures using common MZ inputs."""
import numpy as np

from microtest import LIGHT_YUKAWAS_MZ, YUKAWAS

MASSES = [np.array([LIGHT_YUKAWAS_MZ[i], *YUKAWAS['MZ'][i]])
          / YUKAWAS['MZ'][i][1] for i in (2, 1)]
# Antusch et al., Eqs. (2.5), (2.7). Convert input sines to CKM moduli.
TARGET = np.array([.2251*np.sqrt(1-.0037**2), .04193*np.sqrt(1-.0037**2),
                   3.09e-5, .00370])
ERROR = np.array([.0008, .00041, .07e-5, .00008])


def rotation(masses, deformation):
    a, b, heavy = masses
    c = 1 - deformation
    off12 = np.sqrt(a*b*heavy/c)
    off23 = np.sqrt((c+a)*(c-b)*(heavy-c)/c)
    matrix = [[0, off12, 0], [off12, heavy+b-a-c, off23], [0, off23, c]]
    values, vectors = np.linalg.eigh(matrix)
    if not np.allclose(values, [-a, b, heavy], rtol=1e-8, atol=1e-12):
        raise ArithmeticError('Texture failed to reproduce the input masses')
    return vectors


def observables(parameters, shared):
    up, down = (parameters[0], parameters[0]) if shared else parameters[:2]
    phase = np.diag(np.exp(1j*np.r_[parameters[-2:], 0]))
    ckm = rotation(MASSES[0], up).T @ phase @ rotation(MASSES[1], down)
    jarlskog = (ckm[0, 0]*ckm[1, 1]*ckm[0, 1].conj()*ckm[1, 0].conj()).imag
    return np.array([abs(ckm[0, 1]), abs(ckm[1, 2]), jarlskog, abs(ckm[0, 2])])


def fit(shared, count, starts=140):
    rng = np.random.default_rng(20261221)
    n_deformations = 1 if shared else 2
    keep = slice(0, count)
    step = 1e-6

    def residual(x):
        return ((observables(x, shared) - TARGET)/ERROR)[keep]

    best = None
    held_out = []
    for _ in range(starts):
        x = np.r_[rng.uniform(.01, .75, n_deformations), rng.uniform(-np.pi, np.pi, 2)]
        damping = .01
        for _ in range(160):
            r = residual(x)
            jacobian = np.stack([(residual(x+delta)-residual(x-delta))/(2*step)
                                 for delta in np.eye(len(x))*step], axis=1)
            update = np.linalg.solve(jacobian.T@jacobian+damping*np.eye(len(x)), -jacobian.T@r)
            proposal = x+update
            proposal[:n_deformations] = np.clip(proposal[:n_deformations], 2e-6, .975)
            if np.linalg.norm(residual(proposal)) < np.linalg.norm(r):
                x = proposal
                damping = max(1e-7, damping/2)
            else:
                damping *= 4
            if np.linalg.norm(r) < 1e-7 or damping > 1e8:
                break
        error = float(residual(x)@residual(x))
        if best is None or error < best[0]:
            best = error, x, observables(x, shared)
        if error < 1e-12:
            if count == 4:
                break
            prediction = observables(x, shared)[-1]
            if not any(abs(prediction - old) < 1e-8 for old in held_out):
                held_out.append(prediction)
    return best, sorted(held_out)


if __name__ == '__main__':
    print('observed |Vus| |Vcb| J |Vub|:', TARGET)
    print('light texture / observed |Vub/Vcb|:',
          np.sqrt(MASSES[0][0]/MASSES[0][1]), TARGET[3]/TARGET[1])
    for shared, count in ((True, 3), (True, 4), (False, 4)):
        print('shared deformation, fitted observables:', shared, count)
        print(fit(shared, count))
