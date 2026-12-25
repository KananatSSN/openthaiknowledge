"""ข้อ 32 — the five angles are 72° apart, so A = 0. B = (15/17)(4/5) + (8/17)(3/5) = 84/85, and 84 + 85 = 169.

The angles start at ``start`` degrees; ``t`` is (15, 8) and ``c`` is (4, 5). ``check`` evaluates as printed."""
import math
from fractions import Fraction

PARAMS = {'start': 15, 't': (15, 8), 'c': (4, 5)}
ANSWER = 169
VARIANTS = [{'t': (3, 4)}, {'start': 40, 'c': (5, 13)}, {'t': (5, 12), 'c': (3, 5)}]


def solve(start, t, c):
    h, s = math.isqrt(t[0] ** 2 + t[1] ** 2), math.isqrt(c[1] ** 2 - c[0] ** 2)
    r = Fraction(t[0] * c[0] + t[1] * s, h * c[1])
    return r.numerator + r.denominator


def check(start, t, c):
    a = sum(math.cos(math.radians(start + 72 * k)) for k in range(5))
    r = Fraction(a + math.sin(math.atan(t[0] / t[1]) + math.acos(c[0] / c[1]))).limit_denominator(1000)
    return r.numerator + r.denominator
