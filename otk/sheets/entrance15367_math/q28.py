"""ข้อ 28 — 4n² + 3n = 217 gives n = 7, and 2⁷(2⁸ − 1)/2⁸ = 127.5.

``check`` adds terms until they reach the total."""
from fractions import Fraction as F

PARAMS = {'total': 217}
ANSWER = 127.5
VARIANTS = [{'total': 162}, {'total': 115}]


def solve(total=217):
    n = round((-3 + (9 + 16 * total) ** 0.5) / 8)
    return F(2 ** n * (2 ** (n + 1) - 1), 2 ** 8)


def check(total=217):
    n = s = 0
    while s < total:
        s += 7 + 8 * n
        n += 1
    assert s == total
    return F(sum(2 ** k for k in range(n, 2 * n + 1)), 256)
