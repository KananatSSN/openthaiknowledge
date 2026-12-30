"""ข้อ 18 — 17.1 − 11.1.

``check`` climbs 50 m at a time; h is the height."""
from fractions import Fraction

PARAMS = {'h': 1850}
ANSWER = 6
VARIANTS = [{'h': 1350}]


def solve(h=1850):
    return Fraction(171, 10) - Fraction(6 * h, 1000)


def check(h=1850):
    tenths = 171
    for _ in range(h // 50):
        tenths -= 3
    return tenths / 10

