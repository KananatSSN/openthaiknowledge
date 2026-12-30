"""ข้อ 10 — 12 times 6 seconds.

``check`` flies in steps; d is the distance."""
from fractions import Fraction

PARAMS = {'d': 1200}
ANSWER = 72
VARIANTS = [{'d': 1500}]


def solve(d=1200):
    return Fraction(6 * d, 100)


def check(d=1200):
    seconds = way = 0
    while way < d:
        way += 100
        seconds += 6
    return seconds

