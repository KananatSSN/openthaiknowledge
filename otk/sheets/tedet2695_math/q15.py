"""ข้อ 15 — September: 32.3 − 24.6 = 7.7, so January has 11.0.

``check`` tries the temperatures in tenths; d is the 3.3 in tenths."""
from fractions import Fraction

PARAMS = {'d': 33}
ANSWER = 21
VARIANTS = [{'d': 23}]


def solve(d=33):
    return Fraction(320 - (323 - 246 + d), 10)


def check(d=33):
    return next(Fraction(t, 10) for t in range(400) if (320 - t) - (323 - 246) == d)

