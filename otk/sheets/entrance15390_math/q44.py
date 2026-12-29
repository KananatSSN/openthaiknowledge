"""ข้อ 44 — 0.2 + 0.3 − 2 · 0.06.

``check`` splits hundredths."""
from fractions import Fraction as F

PARAMS = {'both': 6}                            # hundredths
ANSWER = 0.38
VARIANTS = [{'both': 10}, {'both': 0}]


def solve(both=6):
    return F(50 - 2 * both, 100)


def check(both=6):
    first, second = set(range(20)), set(range(20 - both, 50 - both))
    return F(len(first ^ second), 100)
