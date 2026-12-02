"""Theory 3 k: ความจุควอนตัมต่อพื้นที่ของกราฟีน. SI units; numerical adaptation."""

from math import pi, sqrt
from ._quantum import E, HBAR


def solve(density=5000000000000.0, velocity=1150000.0):
    return 2 * E**2 * sqrt(density) / (HBAR * velocity * sqrt(pi))


def check(density=5000000000000.0, velocity=1150000.0):
    step = density * 1e-5
    upper = HBAR * velocity * sqrt(pi * (density + step))
    lower = HBAR * velocity * sqrt(pi * (density - step))
    return E**2 / ((upper - lower) / (2 * step))


PARAMS = {"density": 5000000000000.0, "velocity": 1150000.0}
VARIANTS = [
    {"density": 2500000000000.0, "velocity": 1150000.0},
    {"density": 6000000000000.0, "velocity": 1150000.0},
    {"density": 9000000000000.0, "velocity": 1150000.0},
]
TOL = 1e-8
ANSWER = 0.0005337216070094891
