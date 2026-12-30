"""ข้อ 15 — 9 − 2 − 3 − 1 = 3 ninths. The answer is the option number.

``check`` tries the options; o lists the ninths."""
from fractions import Fraction

PARAMS = {'o': (1, 2, 3, 5, 6)}
ANSWER = 3
VARIANTS = [{'o': (1, 2, 5, 3, 6)}]


def solve(o=(1, 2, 3, 5, 6)):
    return o.index(9 - 2 - 3 - 1) + 1


def check(o=(1, 2, 3, 5, 6)):
    whole = [Fraction(2, 9) + Fraction(3, 9) + Fraction(v, 9) + Fraction(1, 9) for v in o]
    return whole.index(1) + 1

