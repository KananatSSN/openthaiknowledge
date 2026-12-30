"""ข้อ 25 — 3 · 5 + 1.

``check`` shifts the row; n is the 10 rows."""
PARAMS = {'n': 10}
ANSWER = 16
VARIANTS = [{'n': 12}]


def solve(n=10):
    return n // 3 * 5 + (0, 1, 2)[n % 3]


def check(n=10):
    total = 0
    for r in range(n):
        total += sum('*' == 'cs*'[(r + c) % 3] for c in (0, 1, 2, 0, 0))
    return total

