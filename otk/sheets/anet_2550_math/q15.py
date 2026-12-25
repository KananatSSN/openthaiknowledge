"""ข้อ 15 — z³ + (z + 1)³ = 0 is 2z³ + 3z² + 3z + 1 = 0, whose roots add to −3/2.

``c`` is the first 1. ``check`` finds the three roots from 1 + 1/z."""
import cmath
import math
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = Fraction(-3, 2)
VARIANTS = [{'c': 2}, {'c': 8}, {'c': 5}]


def solve(c):
    return Fraction(-3, c + 1)


def check(c):
    W = [cmath.rect(c ** (1 / 3), math.pi * (2 * k + 1) / 3) for k in range(3)]
    Z = [1 / (w - 1) for w in W]
    assert all(abs(c + (1 + 1 / z) ** 3) < 1e-9 for z in Z)
    return sum(Z).real
