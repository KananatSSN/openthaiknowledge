"""ข้อ 14 — 250 + 350 = 600 of 7500.

``check`` uses per cents of the total; a is the per cent reached by A."""
from fractions import Fraction

PARAMS = {'a': 25}
ANSWER = 8
VARIANTS = [{'a': 70}]


def solve(a=25):
    return Fraction(5000 * 20 * a + 2500 * 20 * 70, 100 * 7500)


def check(a=25):
    return Fraction(2, 3) * Fraction(20 * a, 100) + Fraction(1, 3) * Fraction(20 * 70, 100)

