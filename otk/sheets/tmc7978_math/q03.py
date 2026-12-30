"""ข้อ 3 — 3π ≈ 9.42, so the value is (−10)/(−9) − 9/10 = 10/9 − 9/10 = 19/90.

``check`` takes the four whole numbers one by one; k is the 3 in 3π."""
from fractions import Fraction
from math import ceil, floor, pi

PARAMS = {'k': 3}
ANSWER = Fraction(19, 90)
VARIANTS = [{'k': 5}]


def solve(k=3):
    n = floor(k * pi)
    return Fraction(2 * n + 1, n * (n + 1))


def check(k=3):
    return Fraction(floor(-k * pi), ceil(-k * pi)) - Fraction(floor(k * pi), ceil(k * pi))

