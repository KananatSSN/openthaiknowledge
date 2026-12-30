"""ข้อ 14 — 2000/50 − 2000/200.

``check`` moves both minute by minute; d is the 2000 m."""
from fractions import Fraction

PARAMS = {'d': 2000}
ANSWER = 30
VARIANTS = [{'d': 3000}]


def solve(d=2000):
    return Fraction(d, 50) - Fraction(d, 200)


def check(d=2000):
    def minutes(step):
        way = t = 0
        while way < d:
            way, t = way + step, t + 1
        return t
    return minutes(200 // 4) - minutes(200 // 1)

