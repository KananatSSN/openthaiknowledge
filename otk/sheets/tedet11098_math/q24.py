"""ข้อ 24 — V₁/V₂ = 5a : (11/2)a = 10/11.

``check`` rolls the sheet with numbers; n is the 11 of 11/2."""
from fractions import Fraction

PARAMS = {'n': 11}
ANSWER = 21
VARIANTS = [{'n': 13}]


def solve(n=11):
    r = Fraction(5 * 2, n)
    return r.numerator + r.denominator


def check(n=11):
    tall, wide = Fraction(n, 2) * 6, Fraction(5) * 6
    roll = lambda around, height: around * around * height / 4   # times 1/π
    r = roll(wide, tall) / roll(tall, wide)
    return r.numerator + r.denominator

