"""ข้อ 9 — A perfect square needs (6a)² = 4·4·9a, so a = 4.

4x² + 6ax + ka with k = 9. ``check`` matches (2x + t)²."""
from fractions import Fraction

PARAMS = {'k': 9}
ANSWER = 4
VARIANTS = [{'k': 18}, {'k': 27}, {'k': 3}]


def solve(k=9):
    return Fraction(16 * k, 36)


def check(k=9):
    # 4t = 6a and t² = ka
    return next(a for a in (Fraction(i, 12) for i in range(1, 2000)) if (Fraction(3, 2) * a) ** 2 == k * a)
