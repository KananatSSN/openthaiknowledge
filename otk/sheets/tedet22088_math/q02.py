"""ข้อ 2 — 6 · 3.

``check`` fills the vessels one by one; w is the number of litres."""
from fractions import Fraction

PARAMS = {'w': 6}
ANSWER = 18
VARIANTS = [{'w': 8}]


def solve(w=6):
    return 3 * w


def check(w=6):
    rest, n = Fraction(w), 0
    while rest > 0:
        rest -= Fraction(1, 3)
        n += 1
    return n

