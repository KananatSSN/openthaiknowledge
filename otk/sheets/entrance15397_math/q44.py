"""ข้อ 44 — There are 11 terms, and only the middle one has the coefficient 252.

``check`` builds the row by adding neighbours."""
from math import comb

PARAMS = {'n': 10, 'c': 252}
ANSWER = 1 / 11
VARIANTS = [{'n': 9, 'c': 126}]


def solve(n=10, c=252):
    return [comb(n, k) for k in range(n + 1)].count(c) / (n + 1)


def check(n=10, c=252):
    row = [1]
    for _ in range(n):
        row = [a + b for a, b in zip([0] + row, row + [0])]
    return sum(v == c for v in row) / len(row)
