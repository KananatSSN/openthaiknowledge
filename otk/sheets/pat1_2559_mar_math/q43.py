"""ข้อ 43 — the variance is (n + 1)(2n + 1)/6 = 46, so n = 11, and the mean of the cubes is n(n + 1)²/4 = 396.

``check`` builds the data for n = 1, 2, …"""
import math
from fractions import Fraction

PARAMS = {'var': 46}
ANSWER = 396
VARIANTS = [{'var': 11}, {'var': Fraction(5, 2)}, {'var': Fraction(51, 2)}]


def solve(var):
    n = Fraction(-3 + math.isqrt(int(1 + 48 * var)), 4)  # 2n² + 3n + 1 = 6·var
    return n * (n + 1) ** 2 / 4


def check(var):
    for n in range(1, 60):
        data = [s * k for k in range(1, n + 1) for s in (1, -1)]
        mean = Fraction(sum(data), len(data))
        if sum((x - mean) ** 2 for x in data) / len(data) == var:
            return Fraction(sum(k ** 3 for k in range(1, n + 1)), n)
    return None
