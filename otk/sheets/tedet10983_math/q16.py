"""ข้อ 16 — 33.50 a barrel.

``check`` goes month by month in cents; p is the price in October in cents."""
from fractions import Fraction

PARAMS = {'p': 5939}
ANSWER = 335
VARIANTS = [{'p': 6039}]


def solve(p=5939):
    return Fraction(p + 260 + 295 - 59 - 1025 - 2060, 10)


def check(p=5939):
    for change in (260, 295, -59, -1025, -2060):
        p += change
    return 10 * p / 100

