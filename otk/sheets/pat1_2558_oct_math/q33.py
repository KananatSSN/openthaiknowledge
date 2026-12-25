"""ข้อ 33 — f(2) = 6·2 − 4 = 8. The quotient is (x − 2)(x + 3)(√(1 + f) + 3)/(f(x) − 8) → 5·6/f′(2) = 6, so f′(2) = 5.

``limit`` is the 6. ``check`` takes a function with f(2) = 8 and finds the slope that gives the limit."""
import math
from fractions import Fraction

PARAMS = {'limit': 6}
ANSWER = 5
TOL = 1e-4
VARIANTS = [{'limit': 3}, {'limit': 10}, {'limit': 24}]


def solve(limit):
    return Fraction(30, limit)


def check(limit):
    h = 1e-4

    def quotient(m):
        f = lambda x: 8 + m * (x - 2) + (x - 2) ** 2     # the square changes nothing in the limit
        q = lambda x: (x * x + x - 6) / (math.sqrt(1 + f(x)) - 3)
        return (q(2 + h) + q(2 - h)) / 2
    lo, hi = 0.1, 100.0
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if quotient(m) > limit else (lo, m)
    return lo
