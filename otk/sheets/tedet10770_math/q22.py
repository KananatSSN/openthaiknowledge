"""ข้อ 22 — 4 − 1 3/4. The answer is the option number.

``check`` works in quarter beats; o lists the notes."""
from fractions import Fraction

PARAMS = {'o': [(2,), (4,), (8,), (8, 2), (8, 1)]}
ANSWER = 5
VARIANTS = [{'o': [(4,), (8,), (8, 2), (8, 1), (2,)]}]


def solve(o=[(2,), (4,), (8,), (8, 2), (8, 1)]):
    left = 4 - (Fraction(1, 2) + Fraction(1, 4) + 1)
    return [Fraction(sum(x), 4) for x in o].index(left) + 1


def check(o=[(2,), (4,), (8,), (8, 2), (8, 1)]):
    return next(k for k, x in enumerate(o, 1) if 2 + 1 + 4 + sum(x) == 16)

