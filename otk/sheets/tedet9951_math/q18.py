"""ข้อ 18 — 600 m at 60 m a minute.

``check`` follows both minute by minute; m is the start of Rachel."""
from fractions import Fraction

PARAMS = {'m': 10}
ANSWER = 10
VARIANTS = [{'m': 12}]


def solve(m=10):
    return Fraction(60 * m, 120 - 60)


def check(m=10):
    rachel, brother, t = 60 * m, 0, 0
    while brother < rachel:
        rachel += 60
        brother += 120
        t += 1
    return t

