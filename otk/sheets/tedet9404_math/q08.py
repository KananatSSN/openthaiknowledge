"""ข้อ 8 — 525 of 700.

``check`` tries the percentage; a is the number of absent students."""
from fractions import Fraction

PARAMS = {'a': 5}
ANSWER = 75
VARIANTS = [{'a': 55}]


def solve(a=5):
    return Fraction(525, 525 + 170 + a) * 100


def check(a=5):
    return next(p for p in range(101) if p * (525 + 170 + a) == 52500)

