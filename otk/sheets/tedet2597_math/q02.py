"""ข้อ 2 — Three edges of 12, 6 and 6 meet at right angles: 12 · 18/3 = 72.

``check`` halves the box step by step; a is the 12."""
from fractions import Fraction

PARAMS = {'a': 12}
ANSWER = 72
VARIANTS = [{'a': 6}]


def solve(a=12):
    return Fraction(a ** 3, 24)


def check(a=12):
    h = Fraction(a, 2)
    base = a * a - a * h / 2 * 2 - h * h / 2      # the triangle AEF
    assert base * 2 == Fraction(3 * a * a, 4)
    return a * h * h / 6

