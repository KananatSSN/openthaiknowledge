"""ข้อ 26 — C(43, 2r) = C(43, r + 1): r = 1 or 3r + 1 = 43, r = 14; terms 3 and 42 both have C(43, 2) = 903.

``check`` tries every r in Pascal's triangle."""
from math import comb

PARAMS = {'n': 43}
ANSWER = 903
VARIANTS = [{'n': 40}]


def solve(n=43):
    return comb(n, 2)


def check(n=43):
    row = [1]
    for _ in range(n):
        row = [1] + [a + b for a, b in zip(row, row[1:])] + [1]
    v = {row[3 * r - 1] for r in range(1, n) if 2 * r <= n and 3 * r - 1 <= n and row[2 * r] == row[r + 1]}
    return v.pop() if len(v) == 1 else None
