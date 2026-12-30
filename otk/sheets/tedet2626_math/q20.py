"""ข้อ 20 — 10 · 20 + 10.

``check`` builds the figure; n is the 10."""
PARAMS = {'n': 10}
ANSWER = 210
VARIANTS = [{'n': 6}]


def solve(n=10):
    return n * 2 * n + n


def check(n=10):
    piles = [2 * n] * n + [n]
    return sum(h > z for h in piles for z in range(2 * n))

