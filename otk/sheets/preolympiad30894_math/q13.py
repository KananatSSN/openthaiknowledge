"""ข้อ 13 — Dividing by 2x²y²: (12 − 2(5x − 2y))/(2 − (5x − 2y)) = 10/1 = 10.

5x − 2y = k. ``check`` picks x and y on that line."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 10
VARIANTS = [{'k': 3}, {'k': 4}, {'k': -2}]


def solve(k=1):
    return Fraction(12 - 2 * k, 2 - k)


def check(k=1):
    values = set()
    for x in (1, 3, -4):
        y = Fraction(5 * x - k, 2)
        if y:
            top = 8 * x ** 2 * y ** 3 + 24 * x ** 2 * y ** 2 - 20 * x ** 3 * y ** 2
            values.add(top / (4 * x ** 2 * y ** 3 + 4 * x ** 2 * y ** 2 - 10 * x ** 3 * y ** 2))
    assert len(values) == 1
    return values.pop()
