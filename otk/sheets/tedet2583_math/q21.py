"""ข้อ 21 — Each step multiplies the side by √13/5; four steps give 169/625.

``check`` builds the squares with exact points; n is the number of steps."""
from fractions import Fraction
from math import isqrt

PARAMS = {'n': 4}
ANSWER = 169
VARIANTS = [{'n': 2}]


def solve(n=4):
    return 13 ** (n // 2)


def check(n=4):
    p = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)), (Fraction(0), Fraction(1))]
    for _ in range(n):
        p = [(a[0] + (b[0] - a[0]) * Fraction(2, 5), a[1] + (b[1] - a[1]) * Fraction(2, 5)) for a, b in zip(p, p[1:] + p[:1])]
    d = (p[1][0] - p[0][0]) ** 2 + (p[1][1] - p[0][1]) ** 2
    return isqrt(d.numerator) if isqrt(d.numerator) ** 2 == d.numerator else None

