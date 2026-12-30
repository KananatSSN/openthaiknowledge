"""ข้อ 2 — 4 · 3.25.

``check`` walks minute by minute; m is the number of minutes after three hours."""
from fractions import Fraction

PARAMS = {'m': 15}
ANSWER = 13
VARIANTS = [{'m': 45}]


def solve(m=15):
    return Fraction(4 * (180 + m), 60)


def check(m=15):
    way = Fraction(0)
    for _ in range(3 * 60 + m):
        way += Fraction(4, 60)
    return way

