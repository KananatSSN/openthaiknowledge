"""ข้อ 9 — only {3, 4} (diagonal 5) and {6, 8} (diagonal 10) give whole diagonals: 2/8.

The answer is P(whole diagonal). ``solve`` uses ``math.isqrt``; ``check`` uses floating square roots."""

import math
from fractions import Fraction

PARAMS = {'cloths': ((1, 2), (2, 3), (3, 4), (4, 5), (2, 4), (4, 6), (6, 8), (8, 10))}
ANSWER = Fraction(1, 4)
VARIANTS = [{'cloths': ((5, 12), (1, 1), (9, 12))}, {'cloths': ((7, 24), (8, 15), (2, 2), (20, 21))},
            {'cloths': ((1, 3), (2, 5))}]


def solve(cloths=PARAMS['cloths']):
    good = sum(1 for a, b in cloths if math.isqrt(a * a + b * b) ** 2 == a * a + b * b)
    return Fraction(good, len(cloths))


def check(cloths=PARAMS['cloths']):
    good = sum(1 for a, b in cloths if abs(math.hypot(a, b) - round(math.hypot(a, b))) < 1e-9)
    return Fraction(good, len(cloths))
