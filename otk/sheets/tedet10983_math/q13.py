"""ข้อ 13 — 3/2 times 5/7. The answer is the option number.

``check`` tries the options; o is in fourteenths."""
from fractions import Fraction

PARAMS = {'o': [3, 4, 9, 12, 15]}
ANSWER = 5
VARIANTS = [{'o': [4, 9, 12, 15, 3]}]


def solve(o=[3, 4, 9, 12, 15]):
    x = Fraction(31, 14) - Fraction(5, 7)
    return o.index(14 * x * Fraction(5, 7)) + 1


def check(o=[3, 4, 9, 12, 15]):
    # option / (5/7) plus 5/7 has to be 31/14
    return next(k for k, n in enumerate(o, 1) if n * 7 * 7 + 5 * 10 * 7 == 31 * 5 * 7)

