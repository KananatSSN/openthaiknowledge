"""ข้อ 8 — The period of 1 − x is the complement to 999999.

``check`` divides 1 − 5/13 digit by digit; p is the period 384615."""
from fractions import Fraction

PARAMS = {'p': 384615}
ANSWER = 27
VARIANTS = [{'p': 123456}]


def solve(p=384615):
    return sum(map(int, f'{999999 - p:06d}'))


def check(p=384615):
    x = 1 - Fraction(p, 999999)
    total = 0
    for _ in range(6):
        x *= 10
        total += int(x)
        x -= int(x)
    return total

