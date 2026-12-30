"""ข้อ 14 — 7 2/3 over 3. The answer is the option number.

``check`` counts in thirds of a centimetre; o lists the options as fractions."""
from fractions import Fraction

PARAMS = {'o': [(2, 1), (5, 2), (23, 9), (11, 4), (20, 7)]}
ANSWER = 3
VARIANTS = [{'o': [(5, 2), (23, 9), (11, 4), (20, 7), (2, 1)]}]


def solve(o=[(2, 1), (5, 2), (23, 9), (11, 4), (20, 7)]):
    rest = Fraction(19, 3) + Fraction(4, 3)
    return [Fraction(*x) for x in o].index(rest / (Fraction(32, 3) - rest)) + 1


def check(o=[(2, 1), (5, 2), (23, 9), (11, 4), (20, 7)]):
    return next(k for k, (a, b) in enumerate(o, 1) if b * (19 + 4) == a * (32 - 19 - 4))

