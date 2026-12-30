"""ข้อ 14 — 8/8 to 25/8.

``check`` compares fractions; r is the remainder."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 18
VARIANTS = [{'r': 5}]


def solve(r=2):
    return 8 * 3 + r - 8


def check(r=2):
    return sum(1 <= Fraction(n, 8) < 3 + Fraction(r, 8) for n in range(1, 99))

