"""ข้อ 26 — log z = 1 − 24 = −23, so 24/6 + 23/3 = 35/3 and 35² + 3² = 1234.

``check`` uses numbers with the given logarithm."""
from fractions import Fraction
from math import log

PARAMS = {'m': 24}
ANSWER = 1234
VARIANTS = [{'m': 12}]


def solve(m=24):
    value = Fraction(m, 6) - Fraction(1 - m, 3)
    return value.numerator ** 2 + value.denominator ** 2


def check(m=24):
    x, y = 2, 3
    base = (x * y) ** (1 / m)
    z = base / (x * y)
    value = Fraction(log((x * y) ** (1 / 6) / z ** (1 / 3)) / log(base)).limit_denominator(1000)
    return value.numerator ** 2 + value.denominator ** 2
