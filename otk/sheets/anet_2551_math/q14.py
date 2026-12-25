"""ข้อ 14 — squaring A + B = −4C and the like: A·B = 3/2, B·C = −11/8 and C·A = −21/8, together −5/2.

``a``, ``b`` and ``c`` are the lengths and ``k`` the 4. ``check`` builds the vectors in the plane."""
import math
from fractions import Fraction

PARAMS = {'a': 3, 'b': 2, 'c': 1, 'k': 4}
ANSWER = Fraction(-5, 2)
VARIANTS = [{'k': 3}, {'k': 2}, {'a': 2, 'k': 1}]


def solve(a, b, c, k):
    kc = k * c
    ab = Fraction(kc * kc - a * a - b * b, 2)
    return ab + Fraction(a * a - b * b - kc * kc, 2 * k) + Fraction(b * b - a * a - kc * kc, 2 * k)


def check(a, b, c, k):
    # C = (c, 0); A + B = (−kc, 0)
    x = (b * b - a * a - (k * c) ** 2) / (2 * k * c)
    y = math.sqrt(a * a - x * x)
    A, B, C = (x, y), (-k * c - x, -y), (c, 0)
    assert abs(math.hypot(*B) - b) < 1e-9
    dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
    return dot(A, B) + dot(B, C) + dot(C, A)
