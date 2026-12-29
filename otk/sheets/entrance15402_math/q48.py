"""ข้อ 48 — 1.2 · 297/5 + 5 · 37/5 + 3 = 71.28 + 37 + 3 = 111.28.

``check`` finds the amount for each child."""
PARAMS = {'ages': (4, 6, 8, 9, 10)}
ANSWER = 111.28
VARIANTS = [{'ages': (4, 6, 8, 9, 11)}]


def solve(ages=(4, 6, 8, 9, 10)):
    n = len(ages)
    return 1.2 * sum(x * x for x in ages) / n + 5 * sum(ages) / n + 3


def check(ages=(4, 6, 8, 9, 10)):
    y = [(1.2 * x + 5) * x + 3 for x in ages]
    return sum(y) / len(y)
