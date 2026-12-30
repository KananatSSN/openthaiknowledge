"""ข้อ 12 — 72 ÷ 4.8 = 15.

``check`` tries the age; g is the grandfather's age."""
from fractions import Fraction

PARAMS = {'g': 67}
ANSWER = 10
VARIANTS = [{'g': 91}]


def solve(g=67):
    return Fraction(g + 5) / Fraction(48, 10) - 5


def check(g=67):
    return next(a for a in range(1, 100) if 10 * (g + 5) == 48 * (a + 5))

