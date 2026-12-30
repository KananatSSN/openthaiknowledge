"""ข้อ 16 — 2 · 10² − 10.

``check`` adds the piles of the tower; n is the figure 10."""
PARAMS = {'n': 10}
ANSWER = 190
VARIANTS = [{'n': 6}]


def solve(n=10):
    return 2 * n * n - n


def check(n=10):
    return sum(max(n - abs(x) - abs(y), 0) for x in range(-n, n + 1) for y in range(-n, n + 1) if x == 0 or y == 0)

