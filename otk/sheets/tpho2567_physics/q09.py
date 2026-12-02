"""Theory 1 h: แฟกเตอร์การหน่วงจากมวลแก๊ส. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import sqrt, pi


def solve(mass_ratio=0.0001):
    return sqrt(2 * mass_ratio / pi)


def check(mass_ratio=0.0001):
    # Nondimensionalize N kT=M=g=b=1; linearize Newton's law in velocity.
    mean_speed = sqrt(8 / (pi * mass_ratio))
    h = 1e-5
    acceleration = lambda velocity: -1 + (1 - 8 * velocity / (pi * mean_speed))
    return -(acceleration(h) - acceleration(-h)) / (2 * h) / 2


PARAMS = {"mass_ratio": 0.0001}
VARIANTS = [{"mass_ratio": 7e-05}, {"mass_ratio": 0.00013000000000000002}, {"mass_ratio": 0.00017}]
TOL = 1e-06
ANSWER = 0.007978845608028654
