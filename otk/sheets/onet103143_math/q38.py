"""ข้อ 38 — 15 rows from 12 up by 2 end with 40 trees, and 15(12 + 40)/2 = 390.

``check`` adds the rows."""
PARAMS = {'first': 12, 'more': 2, 'rows': 15}
ANSWER = 390
VARIANTS = [{'rows': 20}, {'first': 10, 'more': 3}]


def solve(first=12, more=2, rows=15):
    return rows * (2 * first + (rows - 1) * more) // 2


def check(first=12, more=2, rows=15):
    return sum(first + more * k for k in range(rows))
