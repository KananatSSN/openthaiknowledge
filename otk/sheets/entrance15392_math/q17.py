"""ข้อ 17 — cos θ = 4/5 gives sin(θ/2) = √(1/10), and 1 − 2(3/5)² = 7/25.

``check`` uses the inverse functions."""
from math import asin, atan, cos, hypot, sin, sqrt

PARAMS = {'a': 3, 'b': 4}
ANSWER = sqrt(1 / 10) + 7 / 25
VARIANTS = [{'a': 5, 'b': 12}]


def solve(a=3, b=4):
    c = hypot(a, b)
    return sqrt((1 - b / c) / 2) + 1 - 2 * (a / c) ** 2


def check(a=3, b=4):
    return sin(atan(a / b) / 2) + cos(2 * asin(a / hypot(a, b)))
