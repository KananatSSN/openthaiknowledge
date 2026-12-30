"""ข้อ 3 — 1.25% of 20,000.

``check`` adds the interest of each 100 baht; m is the money."""
from fractions import Fraction

PARAMS = {'m': 20000}
ANSWER = 250
VARIANTS = [{'m': 36000}]


def solve(m=20000):
    return Fraction(125, 10000) * m


def check(m=20000):
    satang = 0
    for _ in range(m // 100):
        satang += 125
    return Fraction(satang, 100)

