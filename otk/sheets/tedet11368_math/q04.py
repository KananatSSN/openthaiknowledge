"""ข้อ 4 — 36 ÷ 4.

``check`` gives four at a time; e is the number eaten."""
from fractions import Fraction

PARAMS = {'e': 12}
ANSWER = 9
VARIANTS = [{'e': 16}]


def solve(e=12):
    return Fraction(48 - e, 4)


def check(e=12):
    left, friends = 48 - e, 0
    while left:
        left -= 4
        friends += 1
    return friends

