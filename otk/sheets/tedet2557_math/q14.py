"""ข้อ 14 — Homes 22.5%, cars 25%; 54% of it in level 5.

``check`` tries the shares in hundredths; g is the angle 81°."""
from fractions import Fraction

PARAMS = {'g': 81}
ANSWER = 135
VARIANTS = [{'g': 99}]


def solve(g=81):
    cars = 100 - Fraction(385, 10) - 12 - 2 - Fraction(100 * g, 360)
    return 10 * cars * Fraction(3 * (100 - 28), 4 * 100)


def check(g=81):
    home = g / 360
    cars = 1 - 0.385 - 0.12 - 0.02 - home
    four = next(k for k in range(101) if k + 3 * k + 28 == 100)
    return round(10 * 100 * cars * 3 * four / 100, 9)

