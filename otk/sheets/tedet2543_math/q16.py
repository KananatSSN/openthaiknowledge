"""ข้อ 16 — 30 points more raise the mean by 3, so tomorrow is test 10.

``check`` tries the numbers of tests; m is the second mean 82."""
from fractions import Fraction

PARAMS = {'m': 82}
ANSWER = 9
VARIANTS = [{'m': 80}]


def solve(m=82):
    return Fraction(96 - 66, 85 - m) - 1


def check(m=82):
    for n in range(1, 200):
        if (n + 1) * 85 - 96 == (n + 1) * m - 66:
            return n
    return None

