"""ข้อ 5 — More than 9 seventeenths.

``check`` tries the numbers; a is the part taken away."""
from fractions import Fraction

PARAMS = {'a': 3}
ANSWER = 10
VARIANTS = [{'a': 5}]


def solve(a=3):
    return 6 + a + 1


def check(a=3):
    return next(x for x in range(1, 99) if Fraction(x, 17) - Fraction(a, 17) > Fraction(6, 17))

