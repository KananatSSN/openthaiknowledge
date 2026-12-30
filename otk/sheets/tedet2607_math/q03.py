"""ข้อ 3 — a = 20 and b = 1/20: 400 − 2 + 400 = 798.

``check`` uses floating point; m is the 800."""
from fractions import Fraction
from math import isqrt, sqrt

PARAMS = {'m': 800}
ANSWER = 798
TOL = 1e-06
VARIANTS = [{'m': 200}]


def solve(m=800):
    a = isqrt(m // 2)
    return Fraction(a * a - Fraction(2 * a, 20) + 400)


def check(m=800):
    a, b = sqrt(m / 2), sqrt(0.0025)
    return round(a * a - 2 * a * b + 1 / b ** 2, 6)

