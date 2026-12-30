"""ข้อ 13 — 40 % and 10 % together are half of the 120 books: 60.

``check`` counts the books of each kind; n is the 120."""
from fractions import Fraction

PARAMS = {'n': 120}
ANSWER = 60
VARIANTS = [{'n': 300}]


def solve(n=120):
    return n * 50 // 100


def check(n=120):
    v = [Fraction(n * p, 100) for p in (40, 23, 15, 10, 12)]
    return max(v) + min(v)

