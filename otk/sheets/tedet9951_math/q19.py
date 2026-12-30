"""ข้อ 19 — 48, 36, 42 and 21.

``check`` works in quarters of group A; a is the number of group A."""
from fractions import Fraction

PARAMS = {'a': 48}
ANSWER = 147
VARIANTS = [{'a': 56}]


def solve(a=48):
    b = a * Fraction(3, 4)
    o = (a + b) / 2
    return a + b + o + 21


def check(a=48):
    part = a // 4
    return 4 * part + 3 * part + 7 * part // 2 + 21

