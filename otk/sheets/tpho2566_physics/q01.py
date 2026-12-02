"""Theory 1 a: รัศมีผิวสัมผัส. SI units; numerical adaptation of a symbolic source part."""

from math import sqrt


def solve(radius=0.1, depth=0.0001):
    return sqrt(2 * radius * depth)


def check(radius=0.1, depth=0.0001):
    # Recover the leading coefficient from the exact spherical cap.
    small = depth * 1e-5
    return sqrt(small * (2 * radius - small)) * sqrt(depth / small)


PARAMS = {"radius": 0.1, "depth": 0.0001}
VARIANTS = [
    {"radius": 0.05, "depth": 0.0001},
    {"radius": 0.15000000000000002, "depth": 0.0001},
    {"radius": 0.2, "depth": 0.0001},
]
TOL = 1e-06

ANSWER = 0.00447213595499958
