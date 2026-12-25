"""ข้อ 22 — |a⃗ + b⃗ + c⃗|² = 0 gives twice the sum = −(5 + 4 + 9), so the sum is −9.

|a⃗|² = 5 is ``a2``. ``check`` closes the triangle in coordinates and adds the three dot products."""
import math
from fractions import Fraction

PARAMS = {'a2': 5, 'b': 2, 'c': 3}
ANSWER = -9
VARIANTS = [{'a2': 9}, {'c': 4}, {'a2': 13, 'b': 5, 'c': 2}]


def solve(a2, b, c):
    return -Fraction(a2 + b * b + c * c, 2)


def check(a2, b, c):
    a = (math.sqrt(a2), 0.0)
    x = (c * c - b * b - a2) / (2 * a[0])                # |a⃗ + b⃗| = c
    bv = (x, math.sqrt(b * b - x * x))
    cv = (-a[0] - bv[0], -bv[1])
    assert abs(math.hypot(*cv) - c) < 1e-9
    dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
    return dot(a, bv) + dot(bv, cv) + dot(cv, a)
