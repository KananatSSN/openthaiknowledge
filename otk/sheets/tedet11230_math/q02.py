"""ข้อ 2 — 1.5 · 10⁸ / (3 · 10⁵).

``check`` lets the light travel; d is the 1.5 in tenths."""
from fractions import Fraction

PARAMS = {'d': 15}
ANSWER = 500
VARIANTS = [{'d': 24}]


def solve(d=15):
    return Fraction(d * 10 ** 7, 3 * 10 ** 5)


def check(d=15):
    far = d * 10 ** 7
    t = 0
    while far > 0:
        far -= 300000
        t += 1
    return t

