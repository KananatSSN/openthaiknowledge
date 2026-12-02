"""Theory 1 d: ระยะยุบมากสุดในการชน. SI units; numerical adaptation of a symbolic source part."""

from math import pi, sqrt


def solve(radius=0.1, speed=2.0, sound=1000.0):
    return (5 * pi / 4) ** 0.4 * (speed / sound) ** 0.8 * radius


def check(radius=0.1, speed=2.0, sound=1000.0):
    # Set rho=1, E=c² and solve energy balance by bisection.
    kinetic = 0.5 * (4 * pi * radius**3 / 3) * speed**2
    lo, hi = 0.0, radius
    for _ in range(100):
        mid = (lo + hi) / 2
        if 8 / 15 * sound**2 * sqrt(radius) * mid**2.5 < kinetic:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


PARAMS = {"radius": 0.1, "speed": 2.0, "sound": 1000.0}
VARIANTS = [
    {"radius": 0.05, "speed": 2.0, "sound": 1000.0},
    {"radius": 0.15000000000000002, "speed": 2.0, "sound": 1000.0},
    {"radius": 0.2, "speed": 2.0, "sound": 1000.0},
]
TOL = 1e-08

ANSWER = 0.001197975539991892
