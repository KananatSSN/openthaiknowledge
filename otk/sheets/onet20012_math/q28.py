"""ข้อ 28 — The income x(140 − 2x) is greatest midway between 0 and 70, at 35 baht.

``check`` tries every price."""
from fractions import Fraction

PARAMS = {'a': 140, 'b': 2}
ANSWER = 35
VARIANTS = [{'a': 200}, {'b': 5}, {'a': 180, 'b': 3}]


def solve(a=140, b=2):
    return Fraction(a, 2 * b)


def check(a=140, b=2):
    return max(range(a // b + 1), key=lambda x: x * (a - b * x))
