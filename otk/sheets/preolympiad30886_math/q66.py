"""ข้อ 66 — a − b = 3 = 3(a + b), so a + b = 1: the numbers are 2 and −1, with squares adding to 5.

The difference is d and k times the sum. ``check`` searches halves."""
from fractions import Fraction

PARAMS = {'d': 3, 'k': 3}
ANSWER = 5
VARIANTS = [{'d': 9}, {'d': 5, 'k': 1}, {'d': 12, 'k': 2}]


def solve(d=3, k=3):
    s = Fraction(d, k)
    return (s * s + d * d) / 2


def check(d=3, k=3):
    halves = [Fraction(i, 2) for i in range(-200, 201)]
    return next(b * b + (b + d) ** 2 for b in halves if k * (2 * b + d) == d)
