"""ข้อ 11 — 11 3/12 and 10 4/12. The answer is the option number.

``check`` works in twelfths; o lists the way and the twelfths."""
from fractions import Fraction

PARAMS = {'o': [(1, 1), (1, 13), (2, 1), (2, 11), (2, 13)]}
ANSWER = 4
VARIANTS = [{'o': [(1, 13), (2, 1), (2, 11), (2, 13), (1, 1)]}]


def solve(o=[(1, 1), (1, 13), (2, 1), (2, 11), (2, 13)]):
    d = 4 + Fraction(2, 3) + 6 + Fraction(7, 12) - (2 + Fraction(3, 4) + 7 + Fraction(7, 12))
    return [(w, Fraction(n, 12)) for w, n in o].index((2, d) if d > 0 else (1, -d)) + 1


def check(o=[(1, 1), (1, 13), (2, 1), (2, 11), (2, 13)]):
    one, two = 56 + 79, 33 + 91
    return next(k for k, (w, n) in enumerate(o, 1) if (one - two if w == 2 else two - one) == n)

