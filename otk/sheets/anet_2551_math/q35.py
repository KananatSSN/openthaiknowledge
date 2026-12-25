"""ข้อ 35 — to the X axis: ½ on [−4, −3], 2 on [−3, −1] and ½ on [−1, 0], together 3.

``k`` is the 2 of −2x³. ``check`` adds thin strips."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'k': 4}, {'k': 1}, {'k': 10}]


def solve(k):
    return Fraction(5, 2) + Fraction(k, 4)


def check(k):
    f = lambda x: x + 3 if x < -1 else -k * x ** 3
    n = 8000
    return 4 / n * sum(abs(f(-4 + (j + 0.5) * 4 / n)) for j in range(n))
