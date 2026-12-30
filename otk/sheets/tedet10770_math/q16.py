"""ข้อ 16 — 600 and 42.

``check`` adds the tax dish by dish; p lists the prices."""
from fractions import Fraction

PARAMS = {'p': (135, 210, 255)}
ANSWER = 642
VARIANTS = [{'p': (135, 210, 355)}]


def solve(p=(135, 210, 255)):
    return sum(p) * Fraction(107, 100)


def check(p=(135, 210, 255)):
    return round(sum(x + 7 * x / 100 for x in p), 6)

