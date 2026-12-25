"""ข้อ 25 — (u + 2v)·(2u + v) = 2 + 2 + 5u·v = 0, so u·v = −4/5.

2 is ``k``. ``check`` turns v until the vectors are perpendicular."""
import math
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(-4, 5)
VARIANTS = [{'k': 3}, {'k': 4}, {'k': Fraction(2, 5)}]


def solve(k):
    return Fraction(-2 * k) / (k * k + 1)


def check(k):
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        c, s = math.cos(t), math.sin(t)
        lo, hi = (t, hi) if (1 + k * c) * (k + c) + k * s * s > 0 else (lo, t)
    return math.cos(lo)
