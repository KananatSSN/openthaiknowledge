"""ข้อ 13 — the tangent is above the curve by (x − n)², so A(n) = n³/3, a square first for n = 3.

``k`` = 1 asks for the first such n; in general it is 3k². ``check`` finds the areas with Simpson's rule."""
from fractions import Fraction
from math import isqrt

PARAMS = {'k': 1}
ANSWER = 3
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 4}]


def solve(k):
    return 3 * k * k


def check(k):
    n, seen = 0, 0
    while seen < k:
        n += 1
        gap = lambda x: -n * (x - n) - (n * x - x * x)
        area = Fraction(n, 6) * (gap(0) + 4 * gap(Fraction(n, 2)) + gap(n))
        seen += area.denominator == 1 and isqrt(area.numerator) ** 2 == area
    return n
