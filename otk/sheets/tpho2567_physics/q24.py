"""Theory 3 c: ค่า eta ที่ทำให้รัศมีต่ำสุดเท่ากับ k เท่าของรัศมีบอร์ a0=eps0 h^2/(pi m e^2)."""

from math import pi, sqrt

from ._matter import E, EPS0, H, ME, kinetic, minimise


def solve(scale=1.0):
    return 2 * pi / sqrt(scale)


def check(scale=1.0):
    # Bisection on eta: numerically minimised radius equals scale*a0.
    target = scale * EPS0 * H**2 / (pi * ME * E**2)

    def rmin(eta):
        radius, _ = minimise(lambda r: kinetic(eta, r) - E**2 / (4 * pi * EPS0 * r), 1e-14, 1e-7)
        return radius

    lo, hi = 0.1, 100.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if rmin(mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


PARAMS = {"scale": 1.0}
VARIANTS = [{"scale": 4.0}, {"scale": 0.25}, {"scale": 2.0}]
TOL = 1e-6
ANSWER = solve(**PARAMS)
