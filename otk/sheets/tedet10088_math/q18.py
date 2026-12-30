"""ข้อ 18 — BE = EF = 2, and BD = 2 · 12/9 = 8/3 = FD.

``check`` uses coordinates; k is the 4 of the ratio."""
from fractions import Fraction
from math import isqrt

PARAMS = {'k': 4}
ANSWER = 11
VARIANTS = [{'k': 2}]


def solve(k=4):
    x = Fraction(12, k + 2) * Fraction(12, 9)
    return x.numerator + x.denominator


def check(k=4):
    # E = (e, 0), F = (2e, 0); D lies over E on the line AB with cos B = 9/12
    e = next(Fraction(i, 60) for i in range(1, 721) if Fraction(12) - 2 * Fraction(i, 60) == k * Fraction(i, 60))
    h2 = e * e * (Fraction(144, 81) - 1)     # tan^2 = 1/cos^2 - 1
    d2 = e * e + h2
    p, r = isqrt(d2.numerator), isqrt(d2.denominator)
    return p + r if p * p == d2.numerator and r * r == d2.denominator else None

