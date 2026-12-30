"""ข้อ 29 — 4/480 + 5/600 + 3/120 = 1/24 an hour.

``check`` moves a load in whole units; c is the number of C trucks 3."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = 3
VARIANTS = [{'c': 8}]


def solve(c=3):
    return 1 / (8 * (Fraction(4, 480) + Fraction(5, 600) + Fraction(c, 120)))


def check(c=3):
    load = 2400
    a, b, k = load // (5 * 8 * 12), load // (12 * 10 * 5), load // (3 * 8 * 5)
    return Fraction(load, 8 * (4 * a + 5 * b + c * k))

