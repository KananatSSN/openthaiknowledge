"""ข้อ 60 — 4g − 3 = 2x + 5, so g = x/2 + 2 and the integral is ¼ + 2.

``check`` solves f(g) = 2x + 5 at points and adds strips."""
PARAMS = {'k': 5}
ANSWER = 2.25
VARIANTS = [{'k': 1}, {'k': 9}]


def solve(k=5):
    return 1 / 4 + (k + 3) / 4


def check(k=5):
    def g(x):
        lo, hi = -50.0, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 4 * m - 3 < 2 * x + k else (lo, m)
        return lo
    return round(sum(g((i + 0.5) / 20) for i in range(20)) / 20, 9)
