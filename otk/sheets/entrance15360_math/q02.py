"""ข้อ 2 — sin(A + B) + sin(A − B) = 2 sin A cos B; B = 30° and the sine rule gives sin A = √3/4, so the value is 3/4.

``deg`` is the angle B. ``check`` builds the triangle from the law of cosines and reads its angles."""
from math import acos, cos, pi, sin, sqrt

PARAMS = {'a2': 3, 'b': 2, 'deg': 30}
ANSWER = 0.75
VARIANTS = [{'a2': 2}, {'deg': 45}]


def solve(a2=3, b=2, deg=30):
    B = deg * pi / 180
    return 2 * sqrt(a2) * sin(B) / b * cos(B)


def check(a2=3, b=2, deg=30):
    B, a = deg * pi / 180, sqrt(a2)
    c = a * cos(B) + sqrt(b * b - a2 * sin(B) ** 2)
    A = acos((b * b + c * c - a2) / (2 * b * c))
    return sin(A + B) + sin(A - B)
