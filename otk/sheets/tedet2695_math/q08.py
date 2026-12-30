"""ข้อ 8 — 144, 160, 176 cm.

``check`` goes back from the end; h is the first height."""
from fractions import Fraction

PARAMS = {'h': 120}
ANSWER = 176
VARIANTS = [{'h': 180}]


def solve(h=120):
    for d in (5, 9, 10):
        h += h // d
    return h


def check(h=120):
    for x in range(1, 999):
        if Fraction(x) * 10 / 11 * 9 / 10 * 5 / 6 == h:
            return x

