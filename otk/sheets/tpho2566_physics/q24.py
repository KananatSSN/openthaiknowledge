"""Theory 3 c: ความยาวคลื่นในกล่องหนึ่งมิติ. SI units; numerical adaptation."""

from math import pi, sin
from ._quantum import bisect_increasing


def solve(length=1e-09, mode=3):
    return 2 * length / mode


def check(length=1e-09, mode=3):
    lo, hi = 2 * length / (mode + 0.25), 2 * length / (mode - 0.25)
    return bisect_increasing(
        lambda wavelength: (-1) ** (mode + 1) * sin(2 * pi * length / wavelength), lo, hi
    )


PARAMS = {"length": 1e-09, "mode": 3}
VARIANTS = [
    {"length": 1e-09, "mode": 1},
    {"length": 1e-09, "mode": 2},
    {"length": 1e-09, "mode": 5},
]
TOL = 1e-8
ANSWER = 6.666666666666667e-10
