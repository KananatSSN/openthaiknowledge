"""ข้อ 16 — The lids weigh 2 · 120 g, the wall 48.96 g per cm: 4760/48.96 ≈ 97.2.

``check`` adds the steel for each height; w is the 5,000 g."""
from fractions import Fraction

PARAMS = {'w': 5000}
ANSWER = 97
VARIANTS = [{'w': 4000}]


def solve(w=5000):
    lids = 2 * 3 * 25 * Fraction(2, 10) * 8
    wall = 3 * (Fraction(52, 10) ** 2 - 25) * 8
    return round((w - lids) / wall)


def check(w=5000):
    weight = lambda h: 8 * (3 * 5.2 ** 2 * h - 3 * 5 ** 2 * h + 2 * 3 * 5 ** 2 * 0.2)
    return min(range(1, 1000), key=lambda h: abs(weight(h) - w))

