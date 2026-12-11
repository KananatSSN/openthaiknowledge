"""ข้อ 13 — A = [−1, 10] and B is x > 2, so C = {3, …, 10}: 8 integers.

The answer is |C| for x² + bx + c ≤ 0 and 5 − 3x > 7 − 4x. ``check`` tests every integer."""

import math

PARAMS = {'b': -9, 'c': -10, 'cut': 2}
ANSWER = 8
VARIANTS = [{'cut': 0}, {'b': -4, 'c': -21, 'cut': -5}, {'b': 0, 'c': -50, 'cut': 3}]


def solve(b=-9, c=-10, cut=2):
    d = math.sqrt(b * b - 4 * c)
    lo, hi = (-b - d) / 2, (-b + d) / 2
    return max(0, math.floor(hi + 1e-12) - max(cut + 1, math.ceil(lo - 1e-12)) + 1)


def check(b=-9, c=-10, cut=2):
    return sum(1 for x in range(-1000, 1001) if x * x + b * x + c <= 0 and x > cut)
