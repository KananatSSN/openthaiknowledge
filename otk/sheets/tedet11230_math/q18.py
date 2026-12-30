"""ข้อ 18 — 3 squares of 1 cell, 7 of 4 cells and 1 of 9 cells.

``check`` counts the stars in every square; s lists the stars as (row, column)."""
PARAMS = {'s': ((1, 2), (3, 3), (4, 1))}
ANSWER = 11
VARIANTS = [{'s': ((1, 2), (3, 3))}]


def solve(s=((1, 2), (3, 3), (4, 1))):
    sums = [[0] * 5 for _ in range(5)]
    for r in range(1, 5):
        for c in range(1, 5):
            sums[r][c] = sums[r - 1][c] + sums[r][c - 1] - sums[r - 1][c - 1] + ((r, c) in s)
    return sum(sums[r][c] - sums[r - k][c] - sums[r][c - k] + sums[r - k][c - k] == 1 for k in range(1, 5) for r in range(k, 5) for c in range(k, 5))


def check(s=((1, 2), (3, 3), (4, 1))):
    n = 0
    for k in range(1, 5):
        for r in range(1, 6 - k):
            for c in range(1, 6 - k):
                n += len([1 for a, b in s if r <= a < r + k and c <= b < c + k]) == 1
    return n

