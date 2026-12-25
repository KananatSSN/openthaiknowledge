"""ข้อ 32 — a = −4, b = −2 and r² = 3²/2, so c = 5 − 4.5 = 0.5 and |a + b + c| = 5.5.

2 is ``d`` in x − y + d = 0. ``check`` puts y = x + d into the circle and makes the discriminant 0."""
from fractions import Fraction

PARAMS = {'d': 2}
ANSWER = Fraction(11, 2)
VARIANTS = [{'d': 0}, {'d': 1}, {'d': -3}]


def solve(d):
    return abs(-4 - 2 + 5 - Fraction((1 + d) ** 2, 2))


def check(d):
    # 2x² + (2d − 6)x + d² − 2d + c = 0
    c = Fraction((2 * d - 6) ** 2, 8) - d * d + 2 * d
    return abs(-4 - 2 + c)
