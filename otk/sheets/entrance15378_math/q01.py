"""ข้อ 1 — subtracting x leaves −(x − 1)²/(x + 2) > 0, that is x < −2.

``check`` tests the whole numbers."""
from fractions import Fraction as F

PARAMS = {'end': 20, 'm': 1}
ANSWER = 18
VARIANTS = [{'end': 12}, {'m': -3}]


def solve(end=20, m=1):
    # (x(2m + 2) − m²)/(x + 2) − x = −(x − m)²/(x + 2)
    return end - 2 - (m < -2)


def check(end=20, m=1):
    return sum(F(x * (2 * m + 2) - m * m, x + 2) > x for x in range(-end, end + 1) if x != -2)
