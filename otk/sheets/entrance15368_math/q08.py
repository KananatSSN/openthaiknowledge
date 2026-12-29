"""ข้อ 8 — cos x = −4/5 and the value is 4(cot x − sec x) = 4(−4/3 + 5/4).

``check`` finds the angle and works the determinant out."""
from math import asin, cos, pi, sin

PARAMS = {'k': 2}
ANSWER = -0.3333333333333333
VARIANTS = [{'k': 3}, {'k': 1}]


def solve(k=2):
    return k * k * (-4 / 3 + 5 / 4)


def check(k=2):
    x = pi - asin(3 / 5)
    a, b, c, d = k / sin(x), k / cos(x), k, k * cos(x)
    return a * d - b * c
