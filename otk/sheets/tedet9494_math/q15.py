"""ข้อ 15 — 50 inches.

``check`` tries the length; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 158}
ANSWER = 127
VARIANTS = [{'p': 258}]


def solve(p=158):
    return Fraction(p + 2 * 21, 4) * Fraction(254, 100)


def check(p=158):
    long = next(x for x in range(22, 999) if 2 * (x + x - 21) == p)
    return round(long * 2.54, 9)

