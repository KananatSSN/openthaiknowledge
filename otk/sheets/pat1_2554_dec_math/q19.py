"""ข้อ 19 — once GAT sits, PAT has 11 places and 2 of them are next to GAT: 9/11.

There are n people. ``check`` lists the places of the two on n numbered chairs."""
from fractions import Fraction

PARAMS = {'n': 12}
ANSWER = Fraction(9, 11)
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 20}]


def solve(n):
    return Fraction(n - 3, n - 1)


def check(n):
    pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
    return Fraction(sum((a - b) % n not in (1, n - 1) for a, b in pairs), len(pairs))
