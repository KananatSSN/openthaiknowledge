"""ข้อ 32 — the corners (3/2, 3/2), (1, 3) and (3, 1) give 9, 10 and 14: the least is 9.

``w`` are the weights 4 and 2. ``check`` uses a grid of halves, which holds the corners."""
from fractions import Fraction

PARAMS = {'w': (4, 2)}
ANSWER = 9
VARIANTS = [{'w': (-1, 2)}, {'w': (3, -1)}, {'w': (1, 1)}]


def solve(w):
    H = Fraction(3, 2)
    return min(w[0] * x + w[1] * y for x, y in ((H, H), (1, 3), (3, 1)))


def check(w):
    return Fraction(min(w[0] * i + w[1] * j for i in range(-20, 21) for j in range(-20, 21)
                        if 3 * i + j >= 12 and i + 3 * j >= 12 and i + j <= 8), 2)
