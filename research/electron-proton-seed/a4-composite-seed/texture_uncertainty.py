"""Leave out the CKM angle theta13 and propagate marginal input errors."""
import numpy as np

from microtest import LIGHT_YUKAWAS_MZ, YUKAWAS, YUKAWA_ERRORS_MZ
from texture_check import rotation


CENTRAL_MASSES = np.array([[LIGHT_YUKAWAS_MZ[i], *YUKAWAS['MZ'][i]] for i in (2, 1)])
MASS_ERRORS = np.array([YUKAWA_ERRORS_MZ[i] for i in (2, 1)])
# Antusch et al., Eq. (2.5), inputs are s12, s23, delta, s13.
CENTRAL_ANGLES = np.array([.2251, .04193, 1.139, .00370])
ANGLE_ERRORS = np.array([.0008, .00041, .023, .00008])
STEP = np.eye(3) * 1e-6


def ckm_inputs(point, masses):
    deformations = [point[0]]*2 if len(point) == 3 else point[:2]
    phase1, phase2 = point[-2:]
    up, down = [rotation(sector, deformation)
                for sector, deformation in zip(masses, deformations, strict=True)]
    ckm = up.T @ np.diag(np.exp(1j*np.array([phase1, phase2, 0]))) @ down
    s13 = abs(ckm[0, 2])
    c13sq = 1 - s13**2
    s12 = abs(ckm[0, 1])/np.sqrt(c13sq)
    s23 = abs(ckm[1, 2])/np.sqrt(c13sq)
    c12 = np.sqrt(1-s12**2)
    c23 = np.sqrt(1-s23**2)
    j = (ckm[0, 0]*ckm[1, 1]*ckm[0, 1].conj()*ckm[1, 0].conj()).imag
    denominator = c12*c23*s12*s23*s13
    sin_delta = j / (denominator*c13sq)
    cos_delta = (abs(ckm[1, 0])**2 - (s12*c23)**2 - (c12*s23*s13)**2)/(2*denominator)
    return np.array([s12, s23, np.arctan2(sin_delta, cos_delta), s13])


def fit(target, masses, initial, full=False):
    count = 4 if full else 3

    def residual(point):
        diff = ckm_inputs(point, masses)[:count]-target[:count]
        diff[2] = (diff[2]+np.pi) % (2*np.pi)-np.pi
        return diff/ANGLE_ERRORS[:count]

    point = initial.copy()
    steps = STEP if len(point) == 3 else np.eye(4)*1e-6
    deform_count = len(point)-2
    damping = .001
    for _ in range(65):
        error = residual(point)
        if np.linalg.norm(error) < 1e-7:
            return point
        jacobian = np.stack([(residual(point+d)-residual(point-d))/2e-6 for d in steps], axis=1)
        delta = np.linalg.solve(jacobian.T@jacobian+damping*np.eye(len(point)), -jacobian.T@error)
        candidate = point+delta
        candidate[:deform_count] = np.clip(candidate[:deform_count], 2e-6, .975)
        if np.linalg.norm(residual(candidate)) < np.linalg.norm(error):
            point = candidate
            damping = max(1e-7, damping/2)
        else:
            damping *= 4
            if damping > 1e9:
                break
    if full:
        return point


def main():
    rng = np.random.default_rng(20261222)
    masses = CENTRAL_MASSES / CENTRAL_MASSES[:, -1:]
    solutions = []
    for _ in range(220):
        start = np.r_[rng.uniform(.02, .92), rng.uniform(-np.pi, np.pi, 2)]
        point = fit(CENTRAL_ANGLES, masses, start)
        if point is None:
            continue
        point[1:] = (point[1:]+np.pi) % (2*np.pi)-np.pi
        if all(np.linalg.norm(point-old) > 1e-5 for old in solutions):
            solutions.append(point)
    solutions.sort(key=lambda point: point[0])
    if not solutions:
        raise RuntimeError('No central branch found')
    print('Central solutions, d, phases and predicted s13:')
    for point in solutions:
        print(point, ckm_inputs(point, masses)[3])

    full_fits = [ckm_inputs(fit(CENTRAL_ANGLES, masses, point, full=True), masses)
                 for point in solutions]
    loss = [sum(((prediction-CENTRAL_ANGLES)/ANGLE_ERRORS)**2) for prediction in full_fits]
    index = np.argmin(loss)
    print('Local full fit with marginal weights:', loss[index], full_fits[index])
    control = [fit(CENTRAL_ANGLES, masses, np.r_[point[0], point], full=True) for point in solutions]
    control.sort(key=lambda point: np.linalg.norm((ckm_inputs(point, masses)-CENTRAL_ANGLES)/ANGLE_ERRORS))
    print('Independent deformation control:', control[0], ckm_inputs(control[0], masses))

    size = 350
    mass_draws = rng.normal(CENTRAL_MASSES, MASS_ERRORS, (size, 2, 3))
    angle_draws = rng.normal(CENTRAL_ANGLES, ANGLE_ERRORS, (size, 4))
    for point in solutions:
        samples = []
        for yukawas, target in zip(mass_draws, angle_draws, strict=True):
            normalized = yukawas / yukawas[:, -1:]
            fitted = fit(target, normalized, point)
            if fitted is not None:
                prediction = ckm_inputs(fitted, normalized)[3]
                samples.append((fitted[0], prediction, target[3]-prediction))
        samples = np.array(samples)
        print('branch d:', point[0], 'successful draws:', len(samples), '/', size)
        print('quantiles (2.5, 16, 50, 84, 97.5 percent), columns d, prediction, measured minus prediction:')
        print(np.quantile(samples, [.025, .16, .5, .84, .975], axis=0))
        print('fraction of gaps >0:', np.mean(samples[:, 2] > 0))


if __name__ == '__main__':
    main()
