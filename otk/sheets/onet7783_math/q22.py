"""ข้อ 22 — 2(x² − 2x) = 3x − 3 becomes 2x² − 7x + 3 = 0, with roots 1/2 and 3: 3.5.

``check`` finds the roots by testing fractions."""
from fractions import Fraction

PARAMS = {'m': 2, 'k': 3, 'c': 3}
ANSWER = 3.5
VARIANTS = [{'k': 1, 'c': 2}, {'k': 5, 'c': 4}, {'k': 7, 'c': 12}]


def solve(m=2, k=3, c=3):
    # 2x² − (2m + k)x + c = 0
    b = 2 * m + k
    assert b * b - 8 * c > 0
    return Fraction(b, 2)


def check(m=2, k=3, c=3):
    grid = {Fraction(p, q) for q in (1, 2) for p in range(-60, 61)}
    roots = [x for x in grid if 2 * (x * x - m * x) == k * x - c]
    assert len(roots) == 2
    return sum(roots)
