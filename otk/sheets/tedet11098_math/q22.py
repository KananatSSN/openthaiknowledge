"""ข้อ 22 — 2 · 192 + 48 · 4 + 28 · 5 + 12 · 3.

``check`` adds the rings on top and the walls; h is the 5 cm."""
from fractions import Fraction

PARAMS = {'h': 5}
ANSWER = 752
VARIANTS = [{'h': 7}]


def solve(h=5):
    return 2 * 3 * 64 + 3 * 16 * 4 + 4 * 7 * h + 3 * 4 * 3


def check(h=5):
    disc = lambda d: 3 * Fraction(d, 2) ** 2
    top = disc(4) + (49 - disc(4)) + (disc(16) - 49)
    walls = 3 * 4 * 3 + 4 * 7 * h + 3 * 16 * 4
    return top + disc(16) + walls

