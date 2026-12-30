"""ข้อ 26 — The entries of C are 3i − j, largest for i = 3, j = 1: 8.

``check`` builds the matrices; rows is the number of rows."""
PARAMS = {'rows': 3}
ANSWER = 8
VARIANTS = [{'rows': 5}]


def solve(rows=3):
    return 3 * rows - 1


def check(rows=3):
    T = [[2 * i + j for j in (1, 2)] for i in range(1, rows + 1)]
    M = [[i - 2 * j for j in (1, 2)] for i in range(1, rows + 1)]
    return max(p + q for r, s in zip(T, M) for p, q in zip(r, s))
