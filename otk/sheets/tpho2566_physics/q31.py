"""Theory 3 j: พารามิเตอร์ความหนาแน่นกราฟีน. SI units; numerical adaptation."""

from math import pi
from ._quantum import EPS0, E, HBAR


def solve(relative=3.9, depth=3e-07, velocity=1150000.0):
    return HBAR**2 * velocity**2 * pi * (relative * EPS0 / depth) ** 2 / (4 * E**4)


def check(relative=3.9, depth=3e-07, velocity=1150000.0):
    # The sum of roots in y=sqrt(n) fixes 2sqrt(n0).
    import numpy as np

    cg = relative * EPS0 / depth
    roots = np.roots([E**2 / cg, HBAR * velocity * pi**0.5, -E * 0.01])
    return float((sum(roots) / 2) ** 2)


PARAMS = {"relative": 3.9, "depth": 3e-07, "velocity": 1150000.0}
VARIANTS = [
    {"relative": 1.95, "depth": 3e-07, "velocity": 1150000.0},
    {"relative": 4.68, "depth": 3e-07, "velocity": 1150000.0},
    {"relative": 7.02, "depth": 3e-07, "velocity": 1150000.0},
]
TOL = 1e-8
ANSWER = 232544554586.92114
