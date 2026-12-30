"""ข้อ 13 — 30 · 15 − 27 · 12.

``check`` adds four strips and corners; h is the width of the path in half metres."""
from fractions import Fraction

PARAMS = {'h': 3}
ANSWER = 126
VARIANTS = [{'h': 2}]


def solve(h=3):
    return (27 + h) * (12 + h) - 27 * 12


def check(h=3):
    return Fraction(2 * h * (27 + 12), 2) + 4 * Fraction(h, 2) ** 2

