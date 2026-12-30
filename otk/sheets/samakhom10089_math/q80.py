"""ข้อ 80 — tan(2 arctan(1/5)) = (2/5)/(24/25) = 5/12, so the difference is 0 and its sine is 0.

``check`` evaluates it; n is the 5 in 1/5."""
from fractions import Fraction
from math import atan, sin, sqrt

PARAMS = {'n': 5}
ANSWER = 0
VARIANTS = [{'n': 2}]


def solve(n=5):
    t = Fraction(2, n) / (1 - Fraction(1, n * n))
    # sin(P − Q) with tan P = t and tan Q = 5/12
    return float(t * 12 - 5) / 13 / sqrt(1 + float(t) ** 2)


def check(n=5):
    return sin(2 * atan(1 / n) - atan(5 / 12))
