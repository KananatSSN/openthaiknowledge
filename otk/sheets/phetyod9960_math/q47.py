"""ข้อ 47 — The greatest value is k = 10/(25 − 16) = 10/9, so a + b = 19.

``check`` scans θ and reads the fraction off."""
from fractions import Fraction
from math import cos, pi, sin

PARAMS = {'q': 4}
ANSWER = 19
VARIANTS = [{'q': 3}]


def solve(q=4):
    k = Fraction(10, 25 - q * q)
    return k.numerator + k.denominator


def check(q=4):
    top = max((1 + sin(t)) / (5 + q * cos(t)) for t in (2 * pi * k / 100000 for k in range(100000)))
    k = Fraction(top).limit_denominator(50)
    assert abs(top - k) < 1e-6
    return k.numerator + k.denominator
