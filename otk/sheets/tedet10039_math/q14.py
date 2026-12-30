"""ข้อ 14 — 1/2, 2/4, 3/6 and 4/8.

``check`` writes the row down; n is its last number."""
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = 4
VARIANTS = [{'n': 13}]


def solve(n=10):
    return len([d for d in range(2, n) if d % 2 == 0])


def check(n=10):
    row = []
    for d in range(2, n):
        row += [Fraction(d)] + [Fraction(k, d) for k in range(1, d)]
    row.append(Fraction(n))
    return row.count(Fraction(1, 2))

