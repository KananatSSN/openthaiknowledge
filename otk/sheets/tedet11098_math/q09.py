"""ข้อ 9 — 3.14 · 2² · 50.

``check`` adds discs of 1 cm; h is the 50 cm."""
from fractions import Fraction

PARAMS = {'h': 50}
ANSWER = 628
VARIANTS = [{'h': 75}]


def solve(h=50):
    return Fraction(314 * 4 * h, 100)


def check(h=50):
    return round(sum(3.14 * (4 / 2) ** 2 for _ in range(h)), 6)

