"""ข้อ 6 — 7 · 3.

``check`` brushes day by day; n is the 3 times."""
PARAMS = {'n': 3}
ANSWER = 21
VARIANTS = [{'n': 2}]


def solve(n=3):
    return 7 * n


def check(n=3):
    return sum(n for _ in range(7))

