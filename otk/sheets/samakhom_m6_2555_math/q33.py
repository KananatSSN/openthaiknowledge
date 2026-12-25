"""ข้อ 33 — xₙ₊₁ ≤ ⅔xₙ² − 3, and below 3 this falls faster and faster, under 0 at last. Only 3, 3, 3, … works.

In general xₙ² ≥ ``k``(xₙ₊₁ + ``c``) on [0, ``top``], where top² = k(top + c). ``check`` follows the largest sequence from starting values."""
import math
from fractions import Fraction

PARAMS = {'k': Fraction(3, 2), 'c': 3, 'top': 3}
ANSWER = 3
VARIANTS = [{'k': 1, 'c': 2, 'top': 2}, {'k': 2, 'c': 4, 'top': 4}, {'k': Fraction(1, 2), 'c': 3, 'top': Fraction(3, 2)}]


def solve(k, c, top):
    return (k + math.sqrt(k * k + 4 * k * c)) / 2


def check(k, c, top):
    def lasts(x):
        for _ in range(300):
            x = x * x / k - c
            if x < 0:
                return False
        return True
    out = [j for j in range(1001) if (lasts(top) if j == 1000 else lasts(float(top) * j / 1000))]
    return top * Fraction(out[0], 1000) if len(out) == 1 else None
