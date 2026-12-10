"""ข้อ 2.1 — a = 91²/(1 + 90²) and a/(a − 1) = 91²/(91² − 1 − 90²) = 8281/180 ≈ 46.0: nearest integer 46.

The answer is the nearest integer. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'m': 91}
ANSWER = 46
VARIANTS = [{'m': 51}, {'m': 21}, {'m': 201}]


def solve(m=91):
    v = Fraction(m * m, m * m - 1 - (m - 1) ** 2)
    return round(v)


def check(m=91):
    a = m * m / (1 + (m - 1) ** 2)
    return round(a / (a - 1))
