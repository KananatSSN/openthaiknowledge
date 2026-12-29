"""ข้อ 70 — Z₁, Z₂ are the complex cube roots of 1: a = −1 and b = 2, so a² + b² = 5.

``check`` raises the numbers to the powers; p is the first exponent."""
from math import sqrt

PARAMS = {'p': 5}
ANSWER = 5
VARIANTS = [{'p': 3}]


def solve(p=5):
    return (2 if p % 3 == 0 else -1) ** 2 + 2 ** 2


def check(p=5):
    z = complex(-0.5, sqrt(3) / 2)
    a, b = z ** p + z.conjugate() ** p, z ** 6 + z.conjugate() ** 6
    return (a * a + b * b).real
