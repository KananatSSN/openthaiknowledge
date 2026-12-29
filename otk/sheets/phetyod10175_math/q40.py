"""ข้อ 40 — Z₁, Z₂ are the complex cube roots of 1: a = −1, b = 2, so (1, 4) is √17 from the origin.

The printed key gives √5, the distance of (a, b). ``check`` raises the numbers to the powers; p is the first exponent."""
from math import hypot, sqrt

PARAMS = {'p': 5}
ANSWER = 17 ** 0.5
VARIANTS = [{'p': 3}]


def solve(p=5):
    a = 2 if p % 3 == 0 else -1
    return sqrt(a ** 4 + 2 ** 4)


def check(p=5):
    z = complex(-0.5, sqrt(3) / 2)
    a, b = (z ** p + z.conjugate() ** p).real, (z ** 6 + z.conjugate() ** 6).real
    return hypot(a * a, b * b)
