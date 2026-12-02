"""Theory 3 d: พลังงานอิเล็กตรอนในกล่อง. SI units; numerical adaptation."""

from math import pi, sin, cos
from ._checks import simpson
from ._quantum import M, H


def solve(length=1e-09, mode=3):
    return H**2 * mode**2 / (8 * M * length**2)


def check(length=1e-09, mode=3):
    # Rayleigh quotient of the standing wave, integrated in x/a.
    k = mode * pi
    norm = simpson(lambda t: sin(k * t) ** 2, 0, 1)
    gradient = simpson(lambda t: (k * cos(k * t)) ** 2, 0, 1)
    return (H / (2 * pi)) ** 2 / (2 * M * length**2) * gradient / norm


PARAMS = {"length": 1e-09, "mode": 3}
VARIANTS = [
    {"length": 5e-10, "mode": 3},
    {"length": 1.2e-09, "mode": 3},
    {"length": 1.8000000000000002e-09, "mode": 3},
]
TOL = 1e-8
ANSWER = 5.421719045005489e-19
