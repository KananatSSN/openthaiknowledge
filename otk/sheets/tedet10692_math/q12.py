"""ข้อ 12 — ∠EAC = ∠ECA, so AE = 15.

``check`` folds the rectangle with coordinates; e is the length EF = 9 (FC = 12 stays)."""
from fractions import Fraction
from math import isqrt

PARAMS = {'e': 9}
ANSWER = 90
VARIANTS = [{'e': 5}]


def solve(e=9):
    return Fraction(isqrt(e * e + 12 * 12) * 12, 2)


def check(e=9):
    # the rectangle has the width 12 and the length w; F is the mirror image of D, and E lies on BC
    for k in range(1, 400):
        w = Fraction(k)
        # E divides BC so that AE = EC = x and x² = (w − x)² + 144
        x = (w * w + 144) / (2 * w)
        if w - x == e:
            return x * 12 / 2
    return None

