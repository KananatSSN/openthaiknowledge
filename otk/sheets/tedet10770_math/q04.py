"""ข้อ 4 — 0.36 and 0.41 are used. The answer is the option number.

``check`` works in hundredths; o is in hundredths."""
from fractions import Fraction

PARAMS = {'o': [13, 18, 23, 34, 47]}
ANSWER = 3
VARIANTS = [{'o': [18, 23, 34, 47, 13]}]


def solve(o=[13, 18, 23, 34, 47]):
    return o.index(100 * (1 - Fraction(9, 25) - Fraction(41, 100))) + 1


def check(o=[13, 18, 23, 34, 47]):
    return next(k for k, x in enumerate(o, 1) if 9 * 4 + 41 + x == 100)

