"""ข้อ 25 — 1 + 2 + … + 13 = 91.

``check`` lays rows from the bottom; n is the number of logs."""
PARAMS = {'n': 100}
ANSWER = 13
VARIANTS = [{'n': 110}]


def solve(n=100):
    k = 0
    while (k + 1) * (k + 2) // 2 <= n:
        k += 1
    return k


def check(n=100):
    best = 0
    for bottom in range(1, n + 1):
        left, row, rows = n, bottom, 0
        while 0 < row <= left:
            left, row, rows = left - row, row - 1, rows + 1
        best = max(best, rows)
    return best

