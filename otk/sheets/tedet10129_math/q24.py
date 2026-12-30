"""ข้อ 24 — 120 less 10 for each miss.

``check`` tries the numbers; s is the score."""
from fractions import Fraction

PARAMS = {'s': 20}
ANSWER = 10
VARIANTS = [{'s': 50}]


def solve(s=20):
    return Fraction(s + 4 * 20, 6 + 4)


def check(s=20):
    return next(c for c in range(21) if sum([6] * c + [-4] * (20 - c)) == s)

