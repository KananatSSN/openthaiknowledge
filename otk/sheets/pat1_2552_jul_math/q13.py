"""ข้อ 13 — with t = arcsin x: 5 sin t = cos t, so tan t = 1/5.

5 is ``k``. ``check`` finds x by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = Fraction(1, 5)
VARIANTS = [{'k': 3}, {'k': 1}, {'k': 12}]


def solve(k):
    return Fraction(1, k)


def check(k):
    lo, hi = 0.0, 1 / k
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.asin(min(1, k * x)) + math.asin(x) < math.pi / 2 else (lo, x)
    return math.tan(math.asin(lo))
