"""ข้อ 6 — 0.25 is less than 0.26, 0.27, 0.28 and 0.29.

``check`` compares hundredths; a is the 53."""
from fractions import Fraction

PARAMS = {'a': 53}
ANSWER = 4
VARIANTS = [{'a': 55}]


def solve(a=53):
    return sum(a - 28 < 20 + d for d in range(1, 10))


def check(a=53):
    return len([d for d in range(1, 10) if Fraction(a, 100) - Fraction(28, 100) < Fraction(2, 10) + Fraction(d, 100)])

