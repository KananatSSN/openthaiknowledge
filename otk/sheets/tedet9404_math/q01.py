"""ข้อ 1 — 2 · 2 + 1.

``check`` works from left to right; a is the 12."""
from fractions import Fraction

PARAMS = {'a': 12}
ANSWER = 5
VARIANTS = [{'a': 18}]


def solve(a=12):
    return Fraction(a, 6) * 2 + 8 - 7


def check(a=12):
    x = a
    for sign, n in (('/', 6), ('*', 2), ('+', 8), ('-', 7)):
        x = {'/': x / n, '*': x * n, '+': x + n, '-': x - n}[sign]
    return x

