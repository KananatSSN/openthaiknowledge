"""ข้อ 41 — a + √(a² + 5) = 15/√(a² + 5) gives 25a² = 100, a = 2 (a > 0). Both f(2) and f(−2) are 15/3 = 5: total 10.

The constants are c = 5 and k = 15 with k > c. ``check`` bisects for a."""
import math

PARAMS = {'c': 5, 'k': 15}
ANSWER = 10
VARIANTS = [{'k': 20}, {'c': 3, 'k': 7}, {'c': 8, 'k': 24}]


def solve(c, k):
    a2 = (k - c) ** 2 / (2 * k - c)
    return 2 * k / math.sqrt(a2 + c)


def check(c, k):
    right = lambda x: x + math.sqrt(x * x + c)
    left = lambda x: k / math.sqrt(x * x + c)
    lo, hi = 0.0, 100.0
    assert right(lo) < left(lo)
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if right(a) < left(a) else (lo, a)
    f = lambda x: right(x) if x >= lo else left(x)
    return f(lo) + f(-lo)
