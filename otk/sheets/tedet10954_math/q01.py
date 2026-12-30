"""ข้อ 1 — 1,540 is 154 tens.

``check`` tries the numbers; a is the first factor."""
from fractions import Fraction

PARAMS = {'a': 35}
ANSWER = 154
VARIANTS = [{'a': 45}]


def solve(a=35):
    return Fraction(a * 44, 10)


def check(a=35):
    return next(x for x in range(9999) if x * 10 == sum([a] * 44))

