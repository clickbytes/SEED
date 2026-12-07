"""Check spectral bounds for two equal row weights and compare with running Yukawas."""

from itertools import product
from math import sqrt

import numpy as np


LOWER = 1 / sqrt(2)
UPPER = sqrt(3 / 2)
ONE_ROW_MINIMUM = 1 / sqrt(3)
SECTORS = ('e', 'd', 'u')

# Each pair is the middle and heaviest Yukawa in its sector. Eq. (2.4) and
# Table 2, Antusch, Hinze and Saad, https://arxiv.org/abs/2510.01312.
YUKAWAS = {
    'MZ': ((5.85042e-4, .0099378), (3.06e-4, .01630), (.00356, .967)),
    '1 TeV': ((5.9465e-4, .010101), (2.68e-4, .01401), (.00311, .8616)),
    '3 TeV': ((5.9833e-4, .010163), (2.54e-4, .01321), (.00295, .8242)),
    '10 TeV': ((6.0022e-4, .010196), (2.42e-4, .01246), (.00280, .7880)),
    '100 TeV': ((6.0327e-4, .010248), (2.22e-4, .01130), (.00257, .7309)),
    '1e7 GeV': ((6.0421e-4, .010264), (1.93e-4, .00961), (.00222, .6462)),
    '1e9 GeV': ((6.0056e-4, .010201), (1.72e-4, .00844), (.00198, .5838)),
    '1e12 GeV': ((5.8939e-4, .010012), (1.50e-4, .00719), (.00171, .5138)),
    '1e16 GeV': ((5.6745e-4, .009639), (1.29e-4, .00606), (.00145, .4454)),
}
LIGHT_YUKAWAS_MZ = (2.77713e-6, 1.54e-5, 7.04e-6)
# Marginal 1-sigma intervals, in light/middle/heavy order, Eq. (2.4).
YUKAWA_ERRORS_MZ = (
    (3.6e-10, 7.5e-8, 1.4e-6),
    (2e-7, 4e-6, 9e-5),
    (1.5e-7, 6e-5, .004),
)


def spectral_check(trials=10_000):
    rng = np.random.default_rng(20261207)
    a, b = rng.normal(size=(2, trials)) + 1j * rng.normal(size=(2, trials))
    # Projective parametrization of Y2^2 + 2 Y1 Y3 = 0. Include the cusp
    # and a rank-two boundary example in addition to the generic samples.
    y = np.column_stack((a * a, a * b, -b * b / 2))
    y = np.vstack((y, [1, 0, 0], [1, 1 - sqrt(3), -(1 - sqrt(3))**2 / 2]))
    y1, y2, y3 = y.T
    matrices = np.stack((
        np.column_stack((y1, y3, y2)),
        np.column_stack((y2, y1, y3)),
        np.column_stack((y3, y2, y1)),
    ), axis=1)
    s = np.r_[10 ** rng.uniform(-5, 0, trials), .01, .01]
    for copies in (1, 2):
        weights = np.ones((len(s), 3))
        weights[:, :copies] = s[:, None]
        singular = np.linalg.svd(weights[:, :, None] * matrices, compute_uv=False)
        ratios = singular[:, 1] / singular[:, 0]
        if copies == 1:
            valid = ratios >= ONE_ROW_MINIMUM - 1e-10
            measured = ratios
        else:
            measured = ratios / s
            valid = (measured >= LOWER - 1e-10) & (measured <= UPPER + 1e-10)
            light_over_middle = singular[:, 2] / singular[:, 1]
            improved_lower = np.sqrt(1.5 * (1 - light_over_middle**2) / (1 + 2 * s**2))
            assert (measured >= improved_lower - 1e-10).all()
        assert valid.all(), f'Unexpected violations for {copies} suppressed rows'
        print(f'{copies} suppressed row(s), {len(s)} cases, '
              f'range [{measured.min():.6f}, {measured.max():.6f}], violations 0')


def s_interval(ratio, exponent=1):
    return (ratio / UPPER)**(1 / exponent), min(1, (ratio / LOWER)**(1 / exponent))


def compare_data():
    for scale, pairs in YUKAWAS.items():
        ratios = tuple(middle / heavy for middle, heavy in pairs)
        spread = max(ratios) / min(ratios)
        assert max(ratios) < ONE_ROW_MINIMUM and spread > UPPER / LOWER
        print(f'{scale:>8}  ' + ' '.join(f'{r:.7f}' for r in ratios)
              + f'  spread {spread:.3f}')

    ratios = tuple(middle / heavy for middle, heavy in YUKAWAS['MZ'])
    for sector, ratio in zip(SECTORS, ratios, strict=True):
        low, high = s_interval(ratio)
        print(f'MZ {sector} common-weight interval [{low:.6f}, {high:.6f}]')

    # A finite catalogue of discrete hypotheses, using only necessary bounds.
    # Remaining entries may fail exact spectra or mixing. No significance claim.
    survivors = []
    for exponents in product(range(1, 7), repeat=3):
        intervals = [s_interval(r, p) for r, p in zip(ratios, exponents, strict=True)]
        low = max(a for a, _ in intervals)
        high = min(b for _, b in intervals)
        if low <= high:
            survivors.append((exponents, low, high))
    print(f'Integer exponents 1 to 6: {len(survivors)} / 216 survive necessary bounds')
    for exponents, low, high in survivors:
        print(f'  powers {exponents}, s in [{low:.6f}, {high:.6f}]')


def common_shape_check():
    # A common circulant shape gives the same det-to-row-norm factor.
    normalized_products = []
    intervals = []
    for light, (middle, heavy) in zip(LIGHT_YUKAWAS_MZ, YUKAWAS['MZ'], strict=True):
        normalized_products.append(light * middle * heavy / (light**2 + middle**2 + heavy**2)**1.5)
        intervals.append(s_interval(middle / heavy))

    def weight_factor(weight):
        return weight**2 / (1 + 2 * weight**2)**1.5

    # The weight factor is nondecreasing on (0, 1].
    largest_down_over_lepton = weight_factor(intervals[1][1]) / weight_factor(intervals[0][0])
    observed_down_over_lepton = normalized_products[1] / normalized_products[0]
    assert observed_down_over_lepton > largest_down_over_lepton
    print(f'MZ common shape: normalized determinant down/lepton '
          f'{observed_down_over_lepton:.6f}, model maximum {largest_down_over_lepton:.6f}')


def lambda_check():
    def upper_weight(r, h):
        return r / sqrt(1.5 * (1 - h**2) - 2 * r**2)

    central = []
    envelope = []
    for light, (middle, heavy), errors in zip(
        LIGHT_YUKAWAS_MZ, YUKAWAS['MZ'], YUKAWA_ERRORS_MZ, strict=True
    ):
        r = middle / heavy
        central.append((r / UPPER, upper_weight(r, light / middle)))
        dl, dm, dh = errors
        envelope.append(((middle - dm) / (heavy + dh) / UPPER,
                         upper_weight((middle + dm) / (heavy - dh), (light + dl) / (middle - dm))))

    for powers in ((2, 3, 4), (3, 4, 6)):
        print(f'MZ powers {powers}, central lambda intervals:')
        for sector, (low, high), power in zip(SECTORS, central, powers, strict=True):
            print(f'  {sector} [{low**(1 / power):.9f}, {high**(1 / power):.9f}]')

    max_power = 40
    for label, bounds in (('central', central), ('1-sigma box', envelope)):
        rooted_bounds = [[(lo**(1 / p), hi**(1 / p)) for p in range(1, max_power + 1)]
                         for lo, hi in bounds]
        count = sum(max(a[0], b[0], c[0]) <= min(a[1], b[1], c[1])
                    for a, b, c in product(*rooted_bounds))
        print(f'MZ light-mass bound, powers 1 to {max_power}, {label}: {count} / {max_power**3}')


if __name__ == '__main__':
    spectral_check()
    compare_data()
    common_shape_check()
    lambda_check()
