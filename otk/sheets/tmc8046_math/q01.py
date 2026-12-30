"""ข้อ 1 — 3/2 · 6/5 · 6/5 · 7/6 = 63/25.

``check`` multiplies whole numbers and reduces; last is the 6."""
from fractions import Fraction

PARAMS = {'last': 6}
ANSWER = Fraction(63, 25)
VARIANTS = [{'last': 3}]


def solve(last=6):
    return Fraction(54, 25) * (1 + Fraction(1, last))


def check(last=6):
    top = bottom = 1
    for n in (2, 5, 5, last):
        top, bottom = top * (n + 1), bottom * n
    return Fraction(top, bottom)

