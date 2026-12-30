"""ข้อ 30 — 25 groups of eight numbers give 16 each.

``check`` adds with the signs; n is the 200."""
PARAMS = {'n': 200}
ANSWER = 400
VARIANTS = [{'n': 160}]


def solve(n=200):
    return n // 8 * 16


def check(n=200):
    return sum(v if (n - v) % 8 < 4 else -v for v in range(1, n + 1))
