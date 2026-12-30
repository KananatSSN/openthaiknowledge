"""ข้อ 4 — 18 + 9 + 1.

``check`` follows the fuel left; t is the 30 litres."""
from fractions import Fraction

PARAMS = {'t': 30}
ANSWER = 28
VARIANTS = [{'t': 40}]


def solve(t=30):
    return Fraction(3 * t, 5) + Fraction(2 * t, 5) * Fraction(3, 4) + 1


def check(t=30):
    left = Fraction(t)
    left -= left * 3 / 5
    left -= left * 3 / 4
    return t - (left - 1)

