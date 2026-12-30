"""ข้อ 20 — 3r²/4 = 2/5 · 30.

``check`` tries the radii; a is the side 10."""
from fractions import Fraction
from math import isqrt

PARAMS = {'a': 10}
ANSWER = 4
VARIANTS = [{'a': 40}]


def solve(a=10):
    square = Fraction(2, 5) * Fraction(a * 6, 2) * Fraction(4, 3)
    return isqrt(int(square)) if isqrt(int(square)) ** 2 == square else None


def check(a=10):
    for r in range(1, 100):
        if 5 * 3 * r * r * 2 == 2 * a * 6 * 4:
            return r
    return None

