"""ข้อ 12 — arccos(−1/2) + arcsin(√3/2) = 2π/3 + π/3 = π.

``check`` evaluates the functions; k is the 4 in 4π/3."""
from math import acos, asin, cos, pi, sin

PARAMS = {'k': 4}
ANSWER = pi
VARIANTS = [{'k': 5}]


def solve(k=4):
    return (6 - k) * pi / 3 + pi / 3


def check(k=4):
    return acos(cos(k * pi / 3)) + asin(sin(2 * pi / 3))
