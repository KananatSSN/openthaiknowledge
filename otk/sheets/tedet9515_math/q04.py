"""ข้อ 4 — 200000 · 0.334 · 0.3 · 0.2 = 4008.

``check`` takes the parts one after the other; m is the 70 percent."""
from fractions import Fraction

PARAMS = {'m': 70}
ANSWER = 4008
VARIANTS = [{'m': 60}]


def solve(m=70):
    return Fraction(200000 * 334 * (100 - m) * 200, 10 ** 8)


def check(m=70):
    single = 200000 * 334 // 1000
    women = single - single * m // 100
    return women // 5

