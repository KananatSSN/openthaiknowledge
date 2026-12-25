"""ข้อ 14 — the corners (3/2, 3/2), (1, 3) and (3, 1) give 108, 136 and 152: the least is 108.

``w`` are the weights 40 and 32. ``check`` uses a grid of halves, which holds the corners."""
from fractions import Fraction

PARAMS = {'w': (40, 32)}
ANSWER = 108
VARIANTS = [{'w': (-4, 3)}, {'w': (5, -2)}, {'w': (1, 1)}]


def solve(w):
    H = Fraction(3, 2)
    return min(w[0] * x + w[1] * y for x, y in ((H, H), (1, 3), (3, 1)))


def check(w):
    return Fraction(min(w[0] * i + w[1] * j for i in range(-20, 21) for j in range(-20, 21)
                        if 6 * i + 2 * j >= 24 and 2 * i + 2 * j <= 16 and 4 * i + 12 * j >= 48), 2)
