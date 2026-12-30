"""ข้อ 1 — 78 of 300 animals.

``check`` adds the shares of the other animals; g is the 78 goats."""
from fractions import Fraction

PARAMS = {'g': 78}
ANSWER = 26
VARIANTS = [{'g': 28}]


def solve(g=78):
    return Fraction(100 * g, 222 + g)


def check(g=78):
    n = 150 + g + 72
    return 100 - 100 * Fraction(150, n) - 100 * Fraction(72, n)

