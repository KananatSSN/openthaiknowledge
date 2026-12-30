"""ข้อ 19 — 21 by 13.

``check`` tries the small square; s is the area of the grey square."""
from fractions import Fraction
from math import isqrt

PARAMS = {'s': 49}
ANSWER = 68
VARIANTS = [{'s': 196}]


def solve(s=49):
    a = isqrt(s)
    b = Fraction(3 * a * 2, 7)
    return 2 * (3 * a + a + b)


def check(s=49):
    a = next(k for k in range(1, 99) if k * k == s)
    c = next(c for c in range(1, 99) if 3 * 2 * c + c == 3 * a)
    return 3 * a + (a + 2 * c) + 3 * 2 * c + c + (2 * c + a)

