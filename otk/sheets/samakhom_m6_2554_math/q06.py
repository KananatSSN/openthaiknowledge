"""ข้อ 6 — x²/16 − (y − 5)²/b² = 1 through (6, 0) gives b² = 20; at x = 8, (y − 5)² = 60: y = 5 + √60.

``a``, ``k``, ``p`` and ``x`` are the 4, 5, 6 and 8. The answer is the upper y. ``check`` finds b and y by bisection."""
import math

PARAMS = {'a': 4, 'k': 5, 'p': 6, 'x': 8}
ANSWER = 5 + math.sqrt(60)
VARIANTS = [{'x': 6}, {'a': 3, 'p': 5}, {'k': 2, 'x': 10}]


def solve(a, k, p, x):
    return k + k * math.sqrt((x * x - a * a) / (p * p - a * a))


def check(a, k, p, x):
    side = lambda u, v, b: (u / a) ** 2 - ((v - k) / b) ** 2
    lo, hi = 1e-6, 1e4
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if side(p, 0, b) < 1 else (lo, b)
    b = lo
    lo, hi = float(k), 1e4
    for _ in range(200):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if side(x, y, b) > 1 else (lo, y)
    return lo
