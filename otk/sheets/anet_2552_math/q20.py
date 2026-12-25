"""ข้อ 20 — the highest point is P(−1, 8), so the slope to (2, 6) is −2/3.

3 is ``k``. ``check`` searches x < 0 for the top."""
import math
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = Fraction(-2, 3)
TOL = 1e-6
VARIANTS = [{'k': 12}, {'k': 27}, {'k': 48}]


def solve(k):
    p = -math.sqrt(k / 3)
    return (6 - (p ** 3 - k * p + 6)) / (2 - p)


def check(k):
    f = lambda x: x ** 3 - k * x + 6
    lo, hi = -math.sqrt(k), 0.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if f(a) < f(b) else (lo, b)
    return (f(lo) - 6) / (lo - 2)
