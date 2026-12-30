"""ข้อ 159 — tan of the first pair is 4/7, of the second 3/11, and together (44 + 21)/(77 − 12) = 1: π/4.

``check`` adds the angles; n is the last denominator."""
from fractions import Fraction
from math import atan, pi

PARAMS = {'n': 8}
ANSWER = pi / 4
VARIANTS = [{'n': 3}]


def solve(n=8):
    t = Fraction(0)
    for k in (3, 5, 7, n):
        t = (t + Fraction(1, k)) / (1 - t * Fraction(1, k))
    return atan(t)


def check(n=8):
    return atan(1 / 3) + atan(1 / 5) + atan(1 / 7) + atan(1 / n)
