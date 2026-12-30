"""ข้อ 25 — d/800 − d/1000 = 8 minutes.

``check`` tries the time of the appointment; a is the 10 minutes."""
from fractions import Fraction

PARAMS = {'a': 10}
ANSWER = 32
VARIANTS = [{'a': 12}]


def solve(a=10):
    return Fraction(4000 * (a - 2), 1000)


def check(a=10):
    return next(800 * (t + a) / 1000 for t in range(0, 1000) if 800 * (t + a) == 1000 * (t + 2))

