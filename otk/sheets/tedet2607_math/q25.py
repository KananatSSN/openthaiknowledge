"""ข้อ 25 — BD : DC = 28 : 20 gives DC = 10; BE : CE = 28 : 20 gives CE = 60.

``check`` measures the bisectors with coordinates; c is the 20."""
from fractions import Fraction
from math import sqrt

PARAMS = {'c': 20}
ANSWER = 70
TOL = 1e-09
VARIANTS = [{'c': 14}]


def solve(c=20):
    return Fraction(24 * c, 28 + c) + Fraction(24 * c, 28 - c)


def check(c=20):
    x = (28 ** 2 + 24 ** 2 - c * c) / 48
    y = sqrt(28 ** 2 - x * x)
    u = complex(-x, -y) / 28
    v = complex(24 - x, -y) / c
    w = u + v                            # inner bisector; the outer one is perpendicular
    d = x - y * w.real / w.imag
    e = x + y * w.imag / w.real
    return round(e - d, 9)

