"""ข้อ 2 — 10/3 · 27/5 + 2.5/6.25 = 18 + 0.4 = 18.4, so the number is 19.

``check`` goes up from 1; a is the 2.5."""
from fractions import Fraction
from math import floor

PARAMS = {'a': 2.5}
ANSWER = 19
VARIANTS = [{'a': 10}]


def solve(a=2.5):
    return floor(18 + a / 6.25) + 1


def check(a=2.5):
    v, n = Fraction(10, 3) * Fraction(27, 5) + Fraction(a) / Fraction(25, 4), 1
    while n <= v:
        n += 1
    return n

