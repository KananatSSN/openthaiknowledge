"""ข้อ 32 — the corners (1, 1), (0, 2), (0, 3) and (9/4, 9/4) give 8, 4, 6 and 18: the largest is 18.

``w`` are the weights 6 and 2. ``check`` uses a grid of quarters, which holds the corners."""
from fractions import Fraction

PARAMS = {'w': (6, 2)}
ANSWER = 18
VARIANTS = [{'w': (1, 4)}, {'w': (-1, 1)}, {'w': (-3, -4)}]


def solve(w):
    q = Fraction(9, 4)
    return max(w[0] * x + w[1] * y for x, y in ((1, 1), (0, 2), (0, 3), (q, q)))


def check(w):
    return Fraction(max(w[0] * i + w[1] * j for i in range(41) for j in range(i, 41) if i + j >= 8 and i + 3 * j <= 36), 4)
