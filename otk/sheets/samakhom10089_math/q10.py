"""ข้อ 10 — sin A cos A = (9/4 − 1)/2 = 5/8, so the sum of cubes is (3/2)(1 − 5/8) = 9/16.

No real A has this sum, which is above √2; ``check`` uses the complex angle."""
from cmath import acos, cos, sin
from math import pi, sqrt

PARAMS = {'s': 1.5}
ANSWER = 9 / 16
VARIANTS = [{'s': 0.5}]


def solve(s=1.5):
    return s * (1 - (s * s - 1) / 2)


def check(s=1.5):
    # sin A + cos A = √2 cos(A − π/4)
    A = acos(s / sqrt(2)) + pi / 4
    assert abs(sin(A) + cos(A) - s) < 1e-12
    value = sin(A) ** 3 + cos(A) ** 3
    assert abs(value.imag) < 1e-9
    return value.real
