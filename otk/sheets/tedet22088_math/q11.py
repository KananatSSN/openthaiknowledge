"""ข้อ 11 — The motorcycle covers 17.5 km.

``check`` tries the way of the motorcycle in tenths; b is ten times the way of the bicycle."""
from fractions import Fraction

PARAMS = {'b': 75}
ANSWER = 10
VARIANTS = [{'b': 150}]


def solve(b=75):
    return Fraction(b, 10) * Fraction(7, 3) - Fraction(b, 10)


def check(b=75):
    return next((m - b) // 10 for m in range(b, 9999) if 3 * m == 7 * b)

