"""Extend the necessary mass bounds and test left-handed heavy-state mixing at MZ."""
from math import atan, ceil, floor, log, sin, sqrt

from microtest import LIGHT_YUKAWAS_MZ, YUKAWAS, YUKAWA_ERRORS_MZ


def intervals(width):
    results = []
    for light, (middle, heavy), errors in zip(
        LIGHT_YUKAWAS_MZ, YUKAWAS['MZ'], YUKAWA_ERRORS_MZ, strict=True
    ):
        dl, dm, dh = (width * val for val in errors)
        r_low = (middle - dm) / (heavy + dh)
        r_high = (middle + dm) / (heavy - dh)
        h_high = (light + dl) / (middle - dm)
        results.append((r_low / sqrt(1.5), r_high / sqrt(1.5*(1-h_high**2) - 2*r_high**2)))
    return results


def first_overlap(bounds, cap):
    # Disjoint weight intervals enforce p_e < p_d < p_u for 0 < lambda < 1.
    logs = [(log(low), log(high)) for low, high in bounds]
    for up in range(1, cap + 1):
        a, b = (val / up for val in logs[2])
        choices = [range(max(1, ceil(high / a)), floor(low / b) + 1)
                   for low, high in logs[:2]]
        for electron in choices[0]:
            for down in choices[1]:
                powers = (electron, down, up)
                low = max(x**(1/p) for (x, _), p in zip(bounds, powers))
                high = min(x**(1/p) for (_, x), p in zip(bounds, powers))
                if low <= high:
                    return powers, low, high


if __name__ == '__main__':
    for width in (0, 1):
        bounds = intervals(width)
        print(width, first_overlap(bounds, 400))
        angle = sum(atan(x / (sqrt(2)*(1-1.5*x*x))) for _, x in bounds[1:])
        print('aligned |Vcb| ceiling / misaligned |Vtb| ceiling:', sin(angle))
    print('data |Vcb|, |Vtb|:', .04193*sqrt(1-.00370**2), sqrt((1-.04193**2)*(1-.00370**2)))
