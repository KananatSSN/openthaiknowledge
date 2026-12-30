"""ข้อ 27 — Twice the speed of the stairs is 1/20 − 1/60 = 1/30, so 60 seconds.

``check`` tries the times; d is the 60."""
from fractions import Fraction

PARAMS = {'d': 60}
ANSWER = 60
VARIANTS = [{'d': 30}]


def solve(d=60):
    return 2 / (Fraction(1, 20) - Fraction(1, d))


def check(d=60):
    # the speeds of the man and of the stairs in floors per second
    return next(t for t in range(21, 2000) if Fraction(1, 20) - Fraction(1, t) - Fraction(1, t) == Fraction(1, d))

