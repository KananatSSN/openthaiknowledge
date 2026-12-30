"""ข้อ 4 — 0.375 − 0.25. The answer is the option number.

``check`` works with 360 turns; o is in thousandths."""
from fractions import Fraction

PARAMS = {'o': [85, 109, 125, 134, 213]}
ANSWER = 3
VARIANTS = [{'o': [109, 125, 134, 213, 85]}]


def solve(o=[85, 109, 125, 134, 213]):
    return o.index((Fraction(15, 40) - Fraction(9, 36)) * 1000) + 1


def check(o=[85, 109, 125, 134, 213]):
    hits = 15 * 9 - 9 * 10
    return next(k for k, x in enumerate(o, 1) if x * 360 == hits * 1000)

