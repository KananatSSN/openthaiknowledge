"""ข้อ 13 — the determinant of u, v, w is 16 − x, so x = 16.

3 is ``k`` in u = i + 3k. ``check`` writes w as a mix of u and v."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 16
VARIANTS = [{'k': 1}, {'k': 2}, {'k': -4}]


def solve(k):
    return 6 * k - 2


def check(k):
    a, b = -3, Fraction(1, 2)                             # from the i and j parts of w = a·u + b·v
    return (-1 - a * k) / b
