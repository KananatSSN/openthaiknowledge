"""ข้อ 11 — 4r²h : 3r²h = 4/3.

``check`` takes numbers for r and h; n is the 3 of 3h."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 64
VARIANTS = [{'n': 5}]


def solve(n=3):
    return 4 ** n if n % 2 else None


def check(n=3):
    r, h = 7, 11
    x = Fraction((2 * r) ** 2 * h, r * r * n * h)
    return x.numerator ** x.denominator

