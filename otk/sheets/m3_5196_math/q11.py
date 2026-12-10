"""ข้อ 11 — n − 24 < 60 gives n < 84, so at most 83 eggs (option 3).

The answer is the most eggs for g given away and fewer than m left. ``check`` tries n."""

PARAMS = {'g': 24, 'm': 60}
ANSWER = 83
VARIANTS = [{'g': 36}, {'m': 50}, {'g': 12, 'm': 100}]


def solve(g=24, m=60):
    return g + m - 1


def check(g=24, m=60):
    return max(n for n in range(0, 10000) if n - g < m)
