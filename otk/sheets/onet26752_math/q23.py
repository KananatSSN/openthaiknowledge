"""ข้อ 23 — 50 % + 34.1 % = 84.1 % of 44 are 37.

``check`` uses the normal distribution; n is the 44."""
from math import erf, sqrt

PARAMS = {'n': 44}
ANSWER = 37
VARIANTS = [{'n': 56}]


def solve(n=44):
    return round(n * 0.841)


def check(n=44):
    return round(n * (1 + erf(1 / sqrt(2))) / 2)

