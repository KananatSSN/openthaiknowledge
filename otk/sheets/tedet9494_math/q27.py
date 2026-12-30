"""ข้อ 27 — N is 42.6.

``check`` tries N; d is the difference in hundredths."""
from fractions import Fraction

PARAMS = {'d': 42174}
ANSWER = 426
VARIANTS = [{'d': 43164}]


def solve(d=42174):
    return Fraction(d, 100) / (10 - Fraction(1, 10)) * 10


def check(d=42174):
    # with N = n/10 the difference is n − n/100
    return next(n for n in range(1, 9999) if 100 * n - n == d)

