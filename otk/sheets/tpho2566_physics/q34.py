"""Theory 3 l: เปรียบเทียบความหนาแน่นโลหะกับกราฟีน. SI units; numerical adaptation."""

from math import pi, sqrt
from . import q32
from ._quantum import EPS0, E, HBAR, bisect_increasing


def solve(voltage=0.01, relative=3.9, depth=3e-07, velocity=1150000.0):
    return (
        relative
        * EPS0
        * voltage
        / (
            depth
            * E
            * q32.solve(voltage=voltage, relative=relative, depth=depth, velocity=velocity)
        )
    )


def check(voltage=0.01, relative=3.9, depth=3e-07, velocity=1150000.0):
    classical = relative * EPS0 * voltage / (depth * E)
    kappa = HBAR * velocity * sqrt(pi * classical) / (E * voltage)

    # With r=nmetal/ngraphene: 1/r+kappa/sqrt(r)=1.
    def f(r):
        return 1 - 1 / r - kappa / sqrt(r)

    hi = 2.0
    while f(hi) < 0:
        hi *= 2
    return bisect_increasing(f, 1.0, hi)


PARAMS = {"voltage": 0.01, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0}
VARIANTS = [
    {"voltage": 0.005, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
    {"voltage": 0.012, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
    {"voltage": 0.018000000000000002, "relative": 3.9, "depth": 3e-07, "velocity": 1150000.0},
]
TOL = 1e-8
ANSWER = 1.430317641882235
