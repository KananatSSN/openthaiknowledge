"""ข้อ 23 — A does 3/5 and B 2/5.

``check`` tries the number; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 60}
ANSWER = 300
VARIANTS = [{'d': 120}]


def solve(d=60):
    a, b = Fraction(1, 20), Fraction(1, 30)
    return d * (a + b) / (a - b)


def check(d=60):
    # together they need 12 hours
    return next(n for n in range(60, 9999, 60) if n // 20 * 12 - n // 30 * 12 == d)

