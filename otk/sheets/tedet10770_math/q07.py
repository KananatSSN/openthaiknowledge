"""ข้อ 7 — 2/10 − 1/10. The answer is the option number.

``check`` compares as whole parts of 60; o lists the half with more land and the denominator."""
from fractions import Fraction

PARAMS = {'o': [('N', 10), ('N', 12), ('N', 15), ('S', 10), ('S', 15)]}
ANSWER = 1
VARIANTS = [{'o': [('N', 12), ('N', 15), ('S', 10), ('S', 15), ('N', 10)]}]


def solve(o=[('N', 10), ('N', 12), ('N', 15), ('S', 10), ('S', 15)]):
    d = Fraction(1, 5) - Fraction(1, 10)
    return [Fraction(1 if h == 'N' else -1, n) for h, n in o].index(d) + 1


def check(o=[('N', 10), ('N', 12), ('N', 15), ('S', 10), ('S', 15)]):
    north, south = 12, 6
    return next(k for k, (h, n) in enumerate(o, 1) if (north - south if h == 'N' else south - north) == 60 // n)

