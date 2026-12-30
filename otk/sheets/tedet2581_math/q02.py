"""ข้อ 2 — (1/3)/(1/48) = 16.

``check`` finds the two numbers first; k is the 48."""
from fractions import Fraction
from math import sqrt

PARAMS = {'k': 48}
ANSWER = 16
VARIANTS = [{'k': 36}]


def solve(k=48):
    return Fraction(k, 3)


def check(k=48):
    s, p = 1 / 3, 1 / k
    d = sqrt(max(0.0, s * s - 4 * p))
    x, y = (s + d) / 2, (s - d) / 2
    return round(1 / x + 1 / y, 6)

