"""ข้อ 23 — 8 · 27 = 27 · 8.

``check`` goes week by week; a is the number in bottle A."""
from fractions import Fraction

PARAMS = {'a': 8}
ANSWER = 27
VARIANTS = [{'a': 16}]


def solve(a=8):
    return Fraction(a * 3 ** 3, 2 ** 3)


def check(a=8):
    for _ in range(3):
        a *= 3
    return next(b for b in range(1, 999) if b * 2 * 2 * 2 == a)

