"""ข้อ 16 — ADE : ABC = 90 : 250 = 9 : 25, so AE : EC = 3 : 2 and CDE = 90 · 2/3 = 60.

``check`` uses coordinates; rest is the 160."""
from fractions import Fraction
from math import isqrt

PARAMS = {'rest': 160}
ANSWER = 60
VARIANTS = [{'rest': 270}]


def solve(rest=160):
    ratio = Fraction(90 + rest, 90)
    k = Fraction(isqrt(ratio.numerator), isqrt(ratio.denominator))          # AC : AE
    return 90 * (k - 1)


def check(rest=160):
    # A(0, 0), D(k, 0), E(0, 180/k); C = (0, t · 180/k), B = (t · k, 0) with t² = (90 + rest)/90
    for n in range(1, 100):
        for d in range(1, 30):
            t = Fraction(n, d)
            if t > 1 and 90 * t * t == 90 + rest:
                return 90 * t * t - 90 - (t * t - t) * 90   # quadrilateral minus triangle BCD

