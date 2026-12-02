"""Theory 3 j: ความหนาแน่นกราฟีนจากสมดุลพลังงาน. SI units; numerical adaptation."""

from math import pi, sqrt
from ._quantum import EPS0, E, HBAR, bisect_increasing


def solve(voltage=0.01, relative=3.9, depth=3e-07, velocity=1150000.0):
    return (
        2
        * (relative * EPS0 / depth)
        * voltage
        / E
        / (
            sqrt(
                (HBAR * velocity * sqrt(pi) * (relative * EPS0 / depth) / E**2) ** 2
                + 4 * (relative * EPS0 / depth) * voltage / E
            )
            + HBAR * velocity * sqrt(pi) * (relative * EPS0 / depth) / E**2
        )
    ) ** 2


def check(voltage=0.01, relative=3.9, depth=3e-07, velocity=1150000.0):
    cg = relative * EPS0 / depth
    return bisect_increasing(
        lambda n: E**2 * n / cg + HBAR * velocity * sqrt(pi * n) - E * voltage, 0, cg * voltage / E
    )


PARAMS = {"voltage": 0.01, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0}
VARIANTS = [
    {"voltage": 0.005, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
    {"voltage": 0.012, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
    {"voltage": 0.018000000000000002, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
]
TOL = 1e-8
ANSWER = 5023285508239.755
