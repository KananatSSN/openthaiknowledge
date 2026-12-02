"""Theory 1 c: พลังงานยืดหยุ่นของผิวสัมผัส. SI units; numerical adaptation of a symbolic source part."""

from math import sqrt
from ._checks import simpson


def solve(modulus=1000000.0, radius=0.1, depth=0.0001):
    return 8 / 15 * modulus * sqrt(radius) * depth**2.5


def check(modulus=1000000.0, radius=0.1, depth=0.0001):
    return simpson(lambda x: 4 / 3 * modulus * sqrt(radius) * x**1.5, 0, depth)


PARAMS = {"modulus": 1000000.0, "radius": 0.1, "depth": 0.0001}
VARIANTS = [
    {"modulus": 500000.0, "radius": 0.1, "depth": 0.0001},
    {"modulus": 1500000.0, "radius": 0.1, "depth": 0.0001},
    {"modulus": 2000000.0, "radius": 0.1, "depth": 0.0001},
]
TOL = 1e-07

ANSWER = 1.686548085423136e-05
