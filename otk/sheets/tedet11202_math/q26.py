"""ข้อ 26 — 10 · 36.

``check`` subtracts row by row; r is the row."""
from fractions import Fraction
from math import comb

PARAMS = {'r': 10}
ANSWER = 360
VARIANTS = [{'r': 9}]


def solve(r=10):
    return r * comb(r - 1, 2)


def check(r=10):
    row = [Fraction(1)]
    for k in range(2, r + 1):
        new = [Fraction(1, k)]
        for x in row:
            new.append(x - new[-1])
        row = new
    return 1 / row[2]

