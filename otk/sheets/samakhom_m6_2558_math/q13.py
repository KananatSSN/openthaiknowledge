"""ข้อ 13 — each piece must be shorter than half: 1 − 3·(½)² = 1/4.

``h`` is the half. ``solve`` takes off the three cases of a long piece; ``check`` adds up strips for the first piece."""
from fractions import Fraction

PARAMS = {'h': Fraction(1, 2)}
ANSWER = Fraction(1, 4)
VARIANTS = [{'h': Fraction(2, 3)}, {'h': Fraction(2, 5)}, {'h': Fraction(9, 10)}]


def solve(h):
    return 1 - 3 * (1 - h) ** 2 + 3 * max(1 - 2 * h, 0) ** 2


def check(h):
    n, total = 600, 0
    for k in range(n):
        a = Fraction(2 * k + 1, 2 * n)                    # first piece; the density is the same everywhere in the triangle
        if a < h:
            total += max(0, min(h, 1 - a) - max(0, 1 - a - h))
    return 2 * total / n
