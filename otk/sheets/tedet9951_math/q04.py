"""ข้อ 4 — 360 and 600 baht.

``check`` buys packs; n is the number of pencils."""
from fractions import Fraction

PARAMS = {'n': 24}
ANSWER = 960
VARIANTS = [{'n': 36}]


def solve(n=24):
    return 12 * Fraction(120, 4) + n * Fraction(300, 12)


def check(n=24):
    cost = 0
    for _ in range(0, 12, 4):
        cost += 120
    for _ in range(0, n, 12):
        cost += 300
    return cost

