"""ข้อ 31 — seat สมชาย: สมหญิง has 2 of the n − 1 seats beside him, and สมศักดิ์ then avoids the one other neighbouring seat.

``check`` lists the seats of the other two."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'n': 8}
ANSWER = F(5, 21)
VARIANTS = [{'n': 6}, {'n': 10}]


def solve(n=8):
    return F(2, n - 1) * F(n - 3, n - 2)


def check(n=8):
    rows = list(permutations(range(1, n), 2))
    return F(sum(y in (1, n - 1) and s not in (1, n - 1) for y, s in rows), len(rows))
