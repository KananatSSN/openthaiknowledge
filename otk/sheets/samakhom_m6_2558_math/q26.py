"""ข้อ 26 — the two fractions are 1/(x + 2) apart and close to 1, where the slope of arctan is ½: the limit is ½.

``k`` is the 1 of x + 1. ``check`` uses large x."""
import math
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = Fraction(1, 2)
VARIANTS = [{'k': 3}, {'k': -1}, {'k': Fraction(1, 2)}]


def solve(k):
    return Fraction(k) / 2


def check(k):
    g = lambda x: x * math.atan(k * (x + 2) / ((x + 2) ** 2 + x * (x + k)))
    return float(2 * g(200000) - g(100000))
