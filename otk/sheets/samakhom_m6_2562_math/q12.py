"""ข้อ 12 — 3x is a whole number, and 0 ≤ x² − 6x + 9 < 1, so |x − 3| < 1: 7/3, 8/3, 3, 10/3 and 11/3.

``c`` is the 7. ``check`` tests every third with the floor."""
import math
from fractions import Fraction

PARAMS = {'c': 7}
ANSWER = (Fraction(7, 3), Fraction(8, 3), 3, Fraction(10, 3), Fraction(11, 3))
VARIANTS = [{'c': 5}, {'c': 6}, {'c': 3}]


def solve(c):
    # (x − 3)² is from 7 − c up to, but not with, 8 − c; x = 3 + k/3
    return tuple(3 + Fraction(k, 3) for k in range(-30, 31) if 9 * (7 - c) <= k * k < 9 * (8 - c))


def check(c):
    X = [Fraction(k, 3) for k in range(-90, 91)]
    return tuple(x for x in X if math.floor(x * x - 3 * x + 2) == 3 * x - c)
