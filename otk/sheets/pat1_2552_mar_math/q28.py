"""ข้อ 28 — the corners (0, 5/4), (3/5, 4/5) and (3, 0) give 25/4, 29/5 and 9: the least is 29/5.

``w`` are the weights 3 and 5. ``check`` uses a grid of twentieths, which holds the corners."""
from fractions import Fraction

PARAMS = {'w': (3, 5)}
ANSWER = Fraction(29, 5)
VARIANTS = [{'w': (1, 1)}, {'w': (1, 4)}, {'w': (3, 1)}]


def solve(w):
    F = Fraction
    return min(w[0] * x + w[1] * y for x, y in ((F(0), F(5, 4)), (F(3, 5), F(4, 5)), (F(3), F(0))))


def check(w):
    return Fraction(min(w[0] * i + w[1] * j for i in range(0, 81) for j in range(0, 81) if 3 * i + 4 * j >= 100 and i + 3 * j >= 60), 20)
