"""ข้อ 13 — 27/(5√5) = (3/√5)³, so the cube root is 3/√5; squaring, 3x = 9/5 and x = 3/5.

The answer is x with √(kx) = ∛(m³/(n√n)). ``check`` evaluates the right side in floating point."""

import math
from fractions import Fraction

PARAMS = {'k': 3, 'm': 3, 'n': 5}
ANSWER = Fraction(3, 5)
VARIANTS = [{'k': 5}, {'m': 2, 'n': 3}, {'k': 2, 'm': 4, 'n': 7}]


def solve(k=3, m=3, n=5):
    return Fraction(m * m, n * k)                    # kx = (m/√n)²


def check(k=3, m=3, n=5):
    rhs = (m ** 3 / (n * math.sqrt(n))) ** (1 / 3)
    return rhs * rhs / k
