"""ข้อ 2 — (180° − 56°)/2.

``check`` tries the angles; t is the 56°."""
from fractions import Fraction

PARAMS = {'t': 56}
ANSWER = 62
VARIANTS = [{'t': 40}]


def solve(t=56):
    return Fraction(180 - t, 2)


def check(t=56):
    return next(b for b in range(1, 90) if t + b + b == 180)

