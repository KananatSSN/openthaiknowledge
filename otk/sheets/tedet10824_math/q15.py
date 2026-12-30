"""ข้อ 15 — 8x = 4y, so y = 2x.

``check`` tries whole x and y; k is the ratio 3."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 5
VARIANTS = [{'k': 7}]


def solve(k=3):
    # (5 + k) x = (1 + k) y
    x, y = 1 + k, 5 + k
    return Fraction(3 * x - 4 * y, x - y)


def check(k=3):
    out = {Fraction(3 * x - 4 * y, x - y) for x in range(1, 60) for y in range(1, 60) if x != y and 5 * x - y == k * (y - x)}
    return out.pop() if len(out) == 1 else None

