"""ข้อ 20 — The triangles at P are similar: the heights are 9.6 and 12, the area 9 · 21.6 = 194.4 = 972/5.

``check`` uses coordinates; p is the 13."""
from fractions import Fraction
from math import sqrt

PARAMS = {'p': 13}
ANSWER = 977
VARIANTS = [{'p': 6.25}]


def solve(p=13):
    h = sqrt(p * p - 25)
    area = Fraction(18, 2) * Fraction(round(h * 18 * 10 ** 6), 10 ** 7)
    return area.numerator + area.denominator


def check(p=13):
    h = Fraction(str(round(sqrt(p * p - 25), 9)))
    k = Fraction(8, 10)
    A, B, C, D = (-k * h, 4), (-k * h, -4), (h, -5), (h, 5)
    ring = (A, B, C, D)
    area = abs(sum(s[0] * t[1] - s[1] * t[0] for s, t in zip(ring, ring[1:] + ring[:1]))) / 2
    return area.numerator + area.denominator

