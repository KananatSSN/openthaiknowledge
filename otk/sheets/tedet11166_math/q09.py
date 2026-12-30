"""ข้อ 9 — 18 of 60. The answer is the option number.

``check`` multiplies across; o lists the fractions."""
from fractions import Fraction

PARAMS = {'o': [(1, 2), (1, 5), (2, 3), (3, 8), (3, 10)]}
ANSWER = 5
VARIANTS = [{'o': [(1, 5), (2, 3), (3, 8), (3, 10), (1, 2)]}]


def solve(o=[(1, 2), (1, 5), (2, 3), (3, 8), (3, 10)]):
    return [Fraction(*x) for x in o].index(Fraction(18, 12 + 18 + 12 + 18)) + 1


def check(o=[(1, 2), (1, 5), (2, 3), (3, 8), (3, 10)]):
    red = 12
    blue = red + 18
    return next(k for k, (a, b) in enumerate(o, 1) if a * (red + 18 + blue) == 18 * b)

