"""ข้อ 19 — 2n + 1 = 11 + 4, so n = 7.

``check`` tries the numbers of stars; m is the 4 missing."""
from fractions import Fraction
from math import isqrt

PARAMS = {'m': 4}
ANSWER = 60
VARIANTS = [{'m': 6}]


def solve(m=4):
    n = Fraction(11 + m - 1, 2)
    return n * n + 11


def check(m=4):
    for stars in range(1, 10000):
        n = isqrt(stars)
        if stars - n * n == 11 and (n + 1) ** 2 - stars == m:
            return stars
    return None

