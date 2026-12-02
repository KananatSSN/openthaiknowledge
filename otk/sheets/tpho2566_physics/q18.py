"""Theory 2 h: เลขคลื่นพาหะของแสงรวม. Authored numerical adaptation; see sheet metadata for conventions."""

from math import pi, cos


def solve(left=1.6, right=1.4, wavelength=5e-07):
    return pi * (left + right) / wavelength


def check(left=1.6, right=1.4, wavelength=5e-07):
    # Locate the first zero of Ex from the two circular waves at t=0.
    lo, hi = 0.0, wavelength / (2 * min(left, right))
    for _ in range(100):
        mid = (lo + hi) / 2
        value = cos(2 * pi * left * mid / wavelength) + cos(2 * pi * right * mid / wavelength)
        if value > 0:
            lo = mid
        else:
            hi = mid
    return pi / (lo + hi)


PARAMS = {"left": 1.6, "right": 1.4, "wavelength": 5e-07}
VARIANTS = [
    {"left": 1.1199999999999999, "right": 1.4, "wavelength": 5e-07},
    {"left": 1.92, "right": 1.4, "wavelength": 5e-07},
    {"left": 2.4000000000000004, "right": 1.4, "wavelength": 5e-07},
]
TOL = 1e-08
ANSWER = 18849555.92153876
