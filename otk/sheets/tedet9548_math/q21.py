"""ข้อ 21 — 3% of 3,000.

``check`` compares the two accounts; r is the rate."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 90
VARIANTS = [{'r': 4}]


def solve(r=3):
    return 100000 * Fraction(r, 100) ** 2


def check(r=3):
    simple = compound = 100000
    for _ in range(2):
        simple += 1000 * r
        compound += compound // 100 * r
    return compound - simple

