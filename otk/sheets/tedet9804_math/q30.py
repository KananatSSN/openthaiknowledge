"""ข้อ 30 — A quarter of every square is left: 3s²/4 = 27.

``check`` tries the sides; r is the 27 cm²."""
from fractions import Fraction
from math import isqrt

PARAMS = {'r': 27}
ANSWER = 6
VARIANTS = [{'r': 48}]


def solve(r=27):
    square = Fraction(4 * r, 3)
    return isqrt(int(square)) if isqrt(int(square)) ** 2 == square else None


def check(r=27):
    for s in range(1, 100):
        left = Fraction(0)
        for n in (2, 3, 4):
            radius = Fraction(s, 2 * n)
            left += s * s - n * n * 3 * radius ** 2
        if left == r:
            return s
    return None
