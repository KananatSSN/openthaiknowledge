"""ข้อ 45 — 2048 = (1 + 1)¹¹, and the ninth term is C(11, 8) = C(11, 3) = 165.

``check`` multiplies (1 + x) eleven times."""
from math import comb

PARAMS = {'t': 9}
ANSWER = 165
VARIANTS = [{'t': 5}]


def solve(t=9):
    return comb(11, t - 1)


def check(t=9):
    row = [1]
    while sum(row) < 2048:
        row = [a + b for a, b in zip([0] + row, row + [0])]
    return row[t - 1] if sum(row) == 2048 else None
