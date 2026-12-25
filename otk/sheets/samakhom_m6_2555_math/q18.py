"""ข้อ 18 — a + b = 63 and a² + b² = 63·35 give (a − b)² = 441: b = 21 or 42.

``n`` and ``mean`` are the 63 and 35. The answer is the values of b in order. ``check`` tries every b."""
import math

PARAMS = {'n': 63, 'mean': 35}
ANSWER = (21, 42)
VARIANTS = [{'n': 9, 'mean': 5}, {'n': 18, 'mean': 10}, {'n': 12, 'mean': 6}]


def solve(n, mean):
    d = math.isqrt(2 * n * mean - n * n)
    return tuple(sorted({(n - d) // 2, (n + d) // 2}))


def check(n, mean):
    return tuple(b for b in range(1, n) if (n - b) * (n - b) + b * b == n * mean)
