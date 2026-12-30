"""ข้อ 30 — The speeds are 10 and 360/30 = 12: x²/10 − 10x/12 = 10 gives x = 15.

``check`` tries the numbers; t is the 10 minutes."""
from fractions import Fraction
from math import sqrt

PARAMS = {'t': 10}
ANSWER = 15
VARIANTS = [{'t': 65}]


def solve(t=10):
    u = 5 / 6                                # x*x/10 - u*x - t = 0
    return round((u + sqrt(u * u + 4 * t / 10)) * 5, 9)


def check(t=10):
    wife = Fraction(60, 6)
    man = wife * 36 / (36 - 6)
    return next(x for x in range(1, 500) if x * x / wife - 10 * x / man == t)
