"""Theory 1 b: แรงตั้งฉากจากความดัน. SI units; numerical adaptation of a symbolic source part."""

from math import sqrt, pi, sin, cos
from ._checks import simpson


def solve(modulus=1000000.0, radius=0.1, depth=0.0001):
    return 4 / 3 * modulus * sqrt(radius) * depth**1.5


def check(modulus=1000000.0, radius=0.1, depth=0.0001):
    a = sqrt(2 * radius * depth)
    p0 = sqrt(2) * modulus * depth / (pi * a)
    return simpson(lambda t: p0 * 2 * pi * a * a * sin(t) * cos(t) ** 2, 0, pi / 2)


PARAMS = {"modulus": 1000000.0, "radius": 0.1, "depth": 0.0001}
VARIANTS = [
    {"modulus": 500000.0, "radius": 0.1, "depth": 0.0001},
    {"modulus": 1500000.0, "radius": 0.1, "depth": 0.0001},
    {"modulus": 2000000.0, "radius": 0.1, "depth": 0.0001},
]
TOL = 1e-07

ANSWER = 0.42163702135578396
