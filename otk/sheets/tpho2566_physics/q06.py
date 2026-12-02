"""Theory 1 f: ความดันสูงสุดขณะชน. SI units; numerical adaptation of a symbolic source part."""

from math import pi, sqrt, sin, cos
from ._checks import simpson


def solve(modulus=1000000.0, speed=2.0, sound=1000.0):
    return (5 / (4 * pi**4)) ** 0.2 * (speed / sound) ** 0.4 * modulus


def check(modulus=1000000.0, speed=2.0, sound=1000.0):
    # Independently solve energy balance for R=rho=1, then
    # normalize a semicircular pressure profile by its total force.
    rho = modulus / sound**2
    kinetic = 0.5 * (4 * pi * rho / 3) * speed**2
    lo, hi = 0.0, 1.0
    for _ in range(100):
        h = (lo + hi) / 2
        if 8 / 15 * modulus * h**2.5 < kinetic:
            lo = h
        else:
            hi = h
    h = (lo + hi) / 2
    a = sqrt(2 * h)
    force = 4 / 3 * modulus * h**1.5
    area_weight = simpson(lambda t: 2 * pi * a * a * sin(t) * cos(t) ** 2, 0, pi / 2)
    return force / area_weight


PARAMS = {"modulus": 1000000.0, "speed": 2.0, "sound": 1000.0}
VARIANTS = [
    {"modulus": 500000.0, "speed": 2.0, "sound": 1000.0},
    {"modulus": 1500000.0, "speed": 2.0, "sound": 1000.0},
    {"modulus": 2000000.0, "speed": 2.0, "sound": 1000.0},
]
TOL = 1e-08

ANSWER = 34839.67561366599
