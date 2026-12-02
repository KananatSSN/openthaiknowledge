"""Theory 1 e: เวลาสัมผัสกำแพง. SI units; numerical adaptation of a symbolic source part."""

from math import sqrt, expm1, log1p
from ._checks import simpson


def solve(depth=0.001, speed=2.0):
    return 2 * 1.47 * depth / speed


def check(depth=0.001, speed=2.0):
    # x=1-t² removes the turning-point square-root singularity.
    def integrand(t):
        if t < 1e-6:
            return 2 / sqrt(2.5)
        return 2 * t / sqrt(-expm1(2.5 * log1p(-t * t))) if t < 1 else 2.0

    return 2 * depth / speed * simpson(integrand, 0, 1)


PARAMS = {"depth": 0.001, "speed": 2.0}
VARIANTS = [
    {"depth": 0.0005, "speed": 2.0},
    {"depth": 0.0015, "speed": 2.0},
    {"depth": 0.002, "speed": 2.0},
]
TOL = 0.002

ANSWER = 0.00147
