"""ข้อ 14 — A² = 1.5 · 10 ÷ 60, so A = 0.5, B = 3, C = 20.

``check`` tries A in tenths; the products are given in tenths."""
from fractions import Fraction
from math import isqrt

PARAMS = {'ab': 15, 'bc': 600, 'ac': 100}
ANSWER = 47
VARIANTS = [{'ab': 20, 'bc': 100, 'ac': 50}]


def solve(ab=15, bc=600, ac=100):
    square = Fraction(ab * ac, bc * 10)
    a = Fraction(isqrt(square.numerator), isqrt(square.denominator))
    assert a * a == square
    return 2 * (a + Fraction(ab, 10) / a + Fraction(ac, 10) / a)


def check(ab=15, bc=600, ac=100):
    for k in range(1, 1000):
        a = Fraction(k, 10)
        b, c = Fraction(ab, 10) / a, Fraction(ac, 10) / a
        if b * c == Fraction(bc, 10):
            return 2 * (a + b + c)

