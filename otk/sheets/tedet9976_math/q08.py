"""ข้อ 8 — 3.4 and 2.3 litres. The answer is the option number.

``check`` works in tenths; o is in tenths of a litre."""
from fractions import Fraction

PARAMS = {'o': [47, 49, 53, 57, 59]}
ANSWER = 4
VARIANTS = [{'o': [49, 53, 57, 59, 47]}]


def solve(o=[47, 49, 53, 57, 59]):
    yellow = 3 + Fraction(2, 5)
    return o.index(10 * (2 * yellow - 1 - Fraction(1, 10))) + 1


def check(o=[47, 49, 53, 57, 59]):
    yellow = 34
    blue = yellow - 11
    return next(k for k, x in enumerate(o, 1) if x == yellow + blue)

