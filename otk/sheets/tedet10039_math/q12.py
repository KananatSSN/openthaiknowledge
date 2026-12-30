"""ข้อ 12 — 19/6 − 31/10 = 1/15. The answer is the option number.

``check`` works with 120 g; o lists the differences, negative when cheddar has more."""
from fractions import Fraction

PARAMS = {'o': [(1, 6), (1, 15), (1, 30), (-1, 6), (-1, 15)]}
ANSWER = 2
VARIANTS = [{'o': [(1, 15), (1, 30), (-1, 6), (-1, 15), (1, 6)]}]


def solve(o=[(1, 6), (1, 15), (1, 30), (-1, 6), (-1, 15)]):
    x = Fraction(76, 24) - Fraction(62, 20)
    return [Fraction(*p) for p in o].index(x) + 1


def check(o=[(1, 6), (1, 15), (1, 30), (-1, 6), (-1, 15)]):
    gap = 76 * 5 - 62 * 6
    return next(k for k, (a, b) in enumerate(o, 1) if a * 120 == gap * b)

