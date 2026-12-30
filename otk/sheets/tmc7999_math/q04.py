"""ข้อ 4 — ∠AFB stands on one side, so it is 180/7 degrees and p + q = 187 = 11 · 17. The printed key has 13.

``check`` measures the angle with coordinates; n is the number of corners. The answer is the pair (p + q, divisors of the options)."""
from fractions import Fraction
from math import atan2, cos, degrees, pi, sin

PARAMS = {'n': 7}
ANSWER = (187, (11,))
VARIANTS = [{'n': 11}]


def solve(n=7):
    f = Fraction(180, n)
    s = f.numerator + f.denominator
    return (s, tuple(d for d in (3, 7, 11, 13) if s % d == 0))


def check(n=7):
    a, b, f = ((cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in (0, 1, 5))
    angle = abs(degrees(atan2(a[1] - f[1], a[0] - f[0]) - atan2(b[1] - f[1], b[0] - f[0])))
    v = Fraction(min(angle, 360 - angle)).limit_denominator(50)
    s = v.numerator + v.denominator
    return (s, tuple(d for d in (3, 7, 11, 13) if s // d * d == s))

